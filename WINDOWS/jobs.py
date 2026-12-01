"""
Téléchargements et imports lancés depuis l'interface de bureau.

Une seule tâche tourne à la fois, dans un thread. L'interface suit son état en
interrogeant le serveur (to_dict) : titres un par un, progression, journal.

Deux destinations :
  - « mp3 »     : fichiers MP3 dans ~/PlaylistManager/<playlist>/ ;
  - « youtube » : playlist privée sur le compte YouTube de l'utilisateur.
"""
import datetime
import hashlib
import json
import random
import re
import socket
import sys
import threading
import time
from pathlib import Path

from matching import find_for_track, track_label
from sources import SERVICE_NAMES, read_excel, read_playlist

MUSIC_DIR = Path.home() / "PlaylistManager"
MUSIC_DIR.mkdir(exist_ok=True)
MAX_RETRIES = 3


def app_dir() -> Path:
    """Dossier de l'application (historique, reprises d'import)."""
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
        self.kind = kind            # "mp3" ou "youtube"
        self.service = service      # spotify, deezer, … ou excel
        self.name = name
        self.status = "preparing"   # preparing, running, done, stopped, quota, error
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

def start_link_job(url: str, dest: str, name: str = "") -> Job:
    from sources import detect_service
    service = detect_service(url)
    if not service:
        raise ValueError("Lien non reconnu.")
    if dest not in ("mp3", "youtube"):
        raise ValueError("Destination inconnue.")
    if dest == "youtube" and service == "youtube":
        raise ValueError("Une playlist YouTube se télécharge en MP3.")
    job = Job(dest, service, name.strip())

    def run(job: Job):
        job.log(f"Lecture de la playlist {SERVICE_NAMES[service]}…")
        _, playlist = read_playlist(url)
        job.name = job.name or playlist["name"]
        job.set_items(playlist["tracks"])
        job.log(f"{len(job.items)} titres trouvés dans « {job.name} ».")
        job.status = "running"
        if dest == "mp3":
            _run_mp3(job)
        else:
            _run_youtube(job, url)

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


# ── Playlist YouTube ──────────────────────────────────────────────────────────

def _run_youtube(job: Job, url: str):
    from youtube import QuotaExceededError, add_videos, create_playlist, get_youtube_service

    key = hashlib.sha1(url.encode()).hexdigest()[:12]
    progress_file = app_dir() / f"progression_{job.service}_{key}.json"
    progress = {}
    if progress_file.exists():
        progress = json.loads(progress_file.read_text(encoding="utf-8"))

    job.log("Connexion au compte YouTube…")
    youtube = get_youtube_service()

    start = progress.get("completed", 0)
    playlist_id = progress.get("playlist_id_yt")
    if start and playlist_id:
        job.log(f"Reprise : {start} titre(s) déjà ajouté(s).")
        for i in range(min(start, len(job.items))):
            job.mark(i, "skip", "déjà ajouté")
    else:
        start = 0
        playlist_id = create_playlist(youtube, job.name)
        job.log(f"Playlist YouTube « {job.name} » créée.")

    def save(completed: int):
        progress_file.write_text(json.dumps({"playlist_id_yt": playlist_id, "completed": completed,
                                             "total": len(job.items)}), encoding="utf-8")
    save(start)

    for i in range(start, len(job.items)):
        job.check_stop()
        label = job.tracks[i]["label"]
        job.mark(i, "run")
        added = []
        try:
            add_videos(youtube, playlist_id, [job.items[i]], on_success=lambda _n: added.append(True))
        except QuotaExceededError:
            job.mark(i, "wait")
            job.status = "quota"
            job.message = (f"Limite quotidienne YouTube atteinte après {i} titres. "
                           "Relancez demain avec le même lien : l'import reprendra ici.")
            job.log(job.message)
            return
        job.mark(i, "ok" if added else "fail", "" if added else "introuvable")
        job.log(("Ajouté : " if added else "Introuvable : ") + label)
        save(i + 1)

    progress_file.unlink(missing_ok=True)
    ok = sum(t["state"] in ("ok", "skip") for t in job.tracks)
    job.message = f"{ok} titre(s) ajoutés à la playlist YouTube « {job.name} »"
    job.folder = f"https://www.youtube.com/playlist?list={playlist_id}"
    _save_history({"mode": job.service, "name": job.name, "count": ok,
                   "date": datetime.date.today().strftime("%d/%m/%Y"), "path": job.folder})


# ── Compte YouTube ────────────────────────────────────────────────────────────

def youtube_connected() -> bool:
    try:
        from youtube import _load_token
        return _load_token() is not None
    except Exception:
        return False


def youtube_login():
    """Ouvre la page de connexion Google dans le navigateur (bloquant)."""
    from youtube import get_youtube_service
    get_youtube_service()
