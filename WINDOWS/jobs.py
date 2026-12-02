"""
Téléchargements et imports lancés depuis l'interface de bureau.

Une seule tâche tourne à la fois, dans un thread. L'interface suit son état en
interrogeant le serveur (to_dict) : titres un par un, progression, journal.

Chaque playlist est téléchargée en MP3 dans ~/Rosewax/<playlist>/.
"""
import datetime
import json
import os
import random
import re
import socket
import sys
import threading
import time
from pathlib import Path

from matching import find_for_track, track_label
from sources import SERVICE_NAMES, read_excel, read_playlist

OLD_MUSIC_DIR = Path.home() / "PlaylistManager"  # nom de l'app avant Rosewax


def _music_dir() -> Path:
    """~/Rosewax ; au premier lancement, l'ancien dossier ~/PlaylistManager y est déplacé.
    ROSEWAX_MUSIC_DIR permet d'utiliser un autre dossier (tests, démonstration)."""
    if os.environ.get("ROSEWAX_MUSIC_DIR"):
        custom = Path(os.environ["ROSEWAX_MUSIC_DIR"])
        custom.mkdir(parents=True, exist_ok=True)
        return custom
    new = Path.home() / "Rosewax"
    if OLD_MUSIC_DIR.is_dir() and not new.exists():
        try:
            OLD_MUSIC_DIR.rename(new)
        except OSError:
            return OLD_MUSIC_DIR  # dossier en cours d'utilisation : on le garde tel quel
    new.mkdir(exist_ok=True)
    return new


MUSIC_DIR = _music_dir()
MAX_RETRIES = 3


def app_dir() -> Path:
    """Dossier des données de l'app (historique). ROSEWAX_DATA_DIR permet d'en utiliser un autre."""
    if os.environ.get("ROSEWAX_DATA_DIR"):
        return Path(os.environ["ROSEWAX_DATA_DIR"])
    if getattr(sys, "frozen", False):
        return Path(sys.executable).parent
    return Path(__file__).parent


def _ffmpeg_location() -> dict:
    return {"ffmpeg_location": sys._MEIPASS} if getattr(sys, "frozen", False) else {}


def safe_name(text: str, max_len: int = 120) -> str:
    text = re.sub(r'[\\/*?:"<>|\x00-\x1f]', "", text or "").strip().rstrip(".")
    return text[:max_len].strip() or "Playlist"


# ── Historique ────────────────────────────────────────────────────────────────

def load_history() -> list:
    try:
        with open(app_dir() / "history.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []


def _save_history(entry: dict):
    history = [entry] + load_history()
    with open(app_dir() / "history.json", "w", encoding="utf-8") as f:
        json.dump(history[:10], f, ensure_ascii=False, indent=2)


# ── Réseau ────────────────────────────────────────────────────────────────────

def _is_connected() -> bool:
    try:
        with socket.create_connection(("8.8.8.8", 53), timeout=3):
            return True
    except OSError:
        return False


class StopRequested(Exception):
    pass


# ── Tâche ─────────────────────────────────────────────────────────────────────

class Job:
    def __init__(self, kind: str, service: str, name: str = ""):
        self.id = str(time.time_ns())
        self.kind = kind            # "mp3" (seule destination)
        self.service = service      # spotify, deezer, … ou excel
        self.name = name
        self.status = "preparing"   # preparing, running, done, stopped, error
        self.message = ""
        self.items: list[dict] = []   # morceaux bruts (voir sources.py)
        self.tracks: list[dict] = []  # état affiché : label, state, note, num
        self.folder = ""
        self.started = time.time()
        self._log: list[str] = []
        self._stop = threading.Event()

    # État lisible par l'interface
    def to_dict(self) -> dict:
        tracks = list(self.tracks)
        return {
            "id": self.id, "kind": self.kind, "service": self.service,
            "service_name": SERVICE_NAMES.get(self.service, self.service),
            "name": self.name, "status": self.status, "message": self.message,
            "folder": self.folder, "started": self.started,
            "total": len(tracks),
            "ok": sum(t["state"] in ("ok", "skip") for t in tracks),
            "failed": sum(t["state"] == "fail" for t in tracks),
            "tracks": tracks,
            "log": self._log[-300:],
            "can_retry": self.kind == "mp3" and self.status in ("done", "stopped")
                         and any(t["state"] == "fail" for t in tracks),
        }

    def log(self, text: str):
        self._log.append(f"[{time.strftime('%H:%M:%S')}] {text}")

    def stop(self):
        self._stop.set()

    def check_stop(self):
        if self._stop.is_set():
            raise StopRequested()

    def set_items(self, items: list[dict], nums: list[int] | None = None):
        self.items = items
        nums = nums or list(range(1, len(items) + 1))
        self.tracks = [{"label": track_label(it), "state": "wait", "note": "", "num": n}
                       for it, n in zip(items, nums)]

    def mark(self, i: int, state: str, note: str = ""):
        self.tracks[i] = {**self.tracks[i], "state": state, "note": note}

    def wait_for_network(self):
        if _is_connected():
            return
        self.log("Connexion internet perdue, attente…")
        while not _is_connected():
            self.check_stop()
            time.sleep(3)
        self.log("Connexion rétablie.")


_jobs: dict[str, Job] = {}
_current: Job | None = None
_lock = threading.Lock()


class Busy(Exception):
    pass


def get_job(job_id: str) -> Job | None:
    return _jobs.get(job_id)


def current_job() -> Job | None:
    return _current


def _launch(job: Job, target, *args):
    global _current
    with _lock:
        if _current and _current.status in ("preparing", "running"):
            raise Busy("Une tâche est déjà en cours.")
        _current = job
        _jobs[job.id] = job

    def runner():
        try:
            target(job, *args)
            if job.status in ("preparing", "running"):
                job.status = "done"
        except StopRequested:
            job.status = "stopped"
            job.message = "Arrêté."
            job.log("Arrêté par l'utilisateur.")
        except Exception as e:
            job.status = "error"
            job.message = str(e)
            job.log(f"ERREUR : {e}")
        finally:
            for i, t in enumerate(job.tracks):
                if t["state"] == "run":
                    job.mark(i, "wait")

    threading.Thread(target=runner, daemon=True).start()
    return job


# ── Lancement ─────────────────────────────────────────────────────────────────

def start_link_job(url: str, name: str = "") -> Job:
    from sources import detect_service
    service = detect_service(url)
    if not service:
        raise ValueError("Lien non reconnu.")
    job = Job("mp3", service, name.strip())

    def run(job: Job):
        job.log(f"Lecture de la playlist {SERVICE_NAMES[service]}…")
        _, playlist = read_playlist(url)
        job.name = job.name or playlist["name"]
        job.set_items(playlist["tracks"])
        job.log(f"{len(job.items)} titres trouvés dans « {job.name} ».")
        job.status = "running"
        _run_mp3(job)

    return _launch(job, run)


def start_excel_job(data: bytes, sheet: str, column: str, first_row: int, name: str) -> Job:
    if not name.strip():
        raise ValueError("Donnez un nom à la playlist.")
    job = Job("mp3", "excel", name.strip())

    def run(job: Job):
        job.log(f"Lecture du fichier Excel (feuille « {sheet} », colonne {column}, ligne {first_row})…")
        job.set_items(read_excel(data, sheet, column, first_row))
        if not job.items:
            raise RuntimeError("Aucun titre trouvé dans cette colonne.")
        job.log(f"{len(job.items)} titres trouvés.")
        job.status = "running"
        _run_mp3(job)

    return _launch(job, run)


def retry_failed(job_id: str) -> Job:
    old = _jobs.get(job_id)
    if not old or old.kind != "mp3":
        raise ValueError("Rien à réessayer.")
    failed = [(it, t["num"]) for it, t in zip(old.items, old.tracks) if t["state"] == "fail"]
    if not failed:
        raise ValueError("Aucun titre manquant.")
    job = Job("mp3", old.service, old.name)
    job.set_items([f[0] for f in failed], [f[1] for f in failed])
    job.status = "running"
    job.log(f"Nouvel essai de {len(failed)} titre(s).")
    return _launch(job, _run_mp3)


# ── MP3 ───────────────────────────────────────────────────────────────────────

def _download_mp3(source: str, out_base: Path):
    import yt_dlp
    opts = {
        "format": "bestaudio/best",
        # « % » a un sens spécial dans les modèles de nom de yt-dlp.
        "outtmpl": str(out_base).replace("%", "%%") + ".%(ext)s",
        "noplaylist": True,
        "quiet": True,
        "no_warnings": True,
        "noprogress": True,
        "socket_timeout": 20,
        # Pochette : miniature YouTube recadrée en carré au centre, intégrée au MP3.
        "writethumbnail": True,
        "postprocessors": [
            {"key": "FFmpegExtractAudio", "preferredcodec": "mp3", "preferredquality": "192"},
            {"key": "FFmpegThumbnailsConvertor", "format": "jpg", "when": "before_dl"},
            {"key": "EmbedThumbnail"},
        ],
        "postprocessor_args": {"thumbnailsconvertor+ffmpeg_o": ["-vf", "crop='min(iw,ih)':'min(iw,ih)'"]},
        **_ffmpeg_location(),
    }
    with yt_dlp.YoutubeDL(opts) as ydl:
        ydl.download([source])


def _tag_mp3(path: Path, item: dict, playlist: str):
    """Écrit titre, artiste et album dans le MP3 (affichés par les lecteurs)."""
    if item.get("query"):
        return
    try:
        from mutagen.easyid3 import EasyID3
        from mutagen.id3 import ID3NoHeaderError
        try:
            tags = EasyID3(str(path))
        except ID3NoHeaderError:
            tags = EasyID3()
        tags["title"] = item.get("title") or path.stem
        if item.get("artists"):
            tags["artist"] = ", ".join(item["artists"])
        tags["album"] = item.get("album") or playlist
        tags.save(str(path))
    except Exception:
        pass  # un tag manquant n'empêche pas d'écouter le fichier


def _run_mp3(job: Job):
    folder = MUSIC_DIR / safe_name(job.name)
    folder.mkdir(parents=True, exist_ok=True)
    job.folder = str(folder)
    width = max(2, len(str(max(t["num"] for t in job.tracks))))

    for i, item in enumerate(job.items):
        job.check_stop()
        label = job.tracks[i]["label"]
        out_base = folder / f"{job.tracks[i]['num']:0{width}d} - {safe_name(label, 100)}"
        mp3 = out_base.with_name(out_base.name + ".mp3")
        if mp3.exists():
            job.mark(i, "skip", "déjà présent")
            continue

        job.mark(i, "run")
        if item.get("url"):
            source = item["url"]
        else:
            try:
                video_id = find_for_track(item)
            except Exception as e:
                video_id = None
                job.log(f"Recherche impossible pour « {label} » : {e}")
            if video_id:
                source = f"https://www.youtube.com/watch?v={video_id}"
            elif item.get("query"):
                source = f"ytsearch1:{item['query']}"  # texte libre : meilleur effort
            else:
                job.mark(i, "fail", "introuvable")
                job.log(f"Introuvable : {label}")
                continue

        for attempt in range(1, MAX_RETRIES + 1):
            job.check_stop()
            try:
                _download_mp3(source, out_base)
                break
            except Exception as e:
                err = str(e).lower()
                if any(k in err for k in ("timed out", "connection", "network", "getaddrinfo")):
                    job.wait_for_network()
                if attempt == MAX_RETRIES:
                    job.log(f"Échec : {label} ({str(e)[:160]})")
                else:
                    time.sleep(3)

        if mp3.exists():
            _tag_mp3(mp3, item, job.name)
            job.mark(i, "ok")
            job.log(f"OK : {label}")
        else:
            job.mark(i, "fail", "téléchargement impossible")

        if i < len(job.items) - 1:
            # Petite pause pour ne pas enchaîner les requêtes trop vite.
            for _ in range(int(random.uniform(1.5, 4) * 10)):
                job.check_stop()
                time.sleep(0.1)

    ok = sum(t["state"] in ("ok", "skip") for t in job.tracks)
    failed = sum(t["state"] == "fail" for t in job.tracks)
    job.message = f"{ok} titre(s) dans « {job.name} »" + (f", {failed} introuvable(s)" if failed else "")
    job.log(job.message)
    missing = [t["label"] for t in job.tracks if t["state"] == "fail"]
    report = folder / "non_trouves.txt"
    if missing:
        report.write_text(f"{len(missing)} titre(s) non trouvé(s) :\n\n" + "\n".join(missing),
                          encoding="utf-8")
    else:
        report.unlink(missing_ok=True)
    if ok:
        _save_history({"mode": job.service, "name": job.name, "count": ok,
                       "date": datetime.date.today().strftime("%d/%m/%Y"), "path": job.folder})
