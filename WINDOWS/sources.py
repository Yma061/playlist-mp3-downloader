"""
Lecture d'une playlist à partir de son lien, quel que soit le service.

Chaque morceau est un dict :
  - title, artists, album, duration : infos connues du morceau ;
  - url : présent seulement pour YouTube et SoundCloud, où l'audio se télécharge
    directement ; pour Spotify, Deezer et Apple Music, l'audio est cherché sur
    YouTube Music (voir matching.py).
"""
import re

SERVICES = {
    "spotify":    re.compile(r"open\.spotify\.com/(intl-[a-z]+/)?playlist/", re.I),
    "deezer":     re.compile(r"deezer\.(com|page\.link)/|link\.deezer\.com|dzr\.page\.link", re.I),
    "applemusic": re.compile(r"music\.apple\.com/.+/playlist/", re.I),
    "soundcloud": re.compile(r"soundcloud\.com/.+/sets/", re.I),
    "youtube":    re.compile(r"(youtube\.com/(playlist|watch)\?.*list=|youtu\.be/.*list=)", re.I),
}
SERVICE_NAMES = {"spotify": "Spotify", "deezer": "Deezer", "applemusic": "Apple Music",
                 "soundcloud": "SoundCloud", "youtube": "YouTube", "excel": "Excel"}
DIRECT = {"youtube", "soundcloud"}


def detect_service(url: str) -> str | None:
    for service, pattern in SERVICES.items():
        if pattern.search(url or ""):
            return service
    return None


def _read_with_ytdlp(url: str) -> dict:
    import yt_dlp
    opts = {"quiet": True, "no_warnings": True, "extract_flat": True, "skip_download": True}
    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(url, download=False) or {}
    entries = [e for e in info.get("entries") or [] if e]
    if entries and not any(e.get("title") for e in entries):
        # SoundCloud ne donne pas les titres en lecture rapide : lecture complète.
        opts.pop("extract_flat")
        with yt_dlp.YoutubeDL(opts) as ydl:
            info = ydl.extract_info(url, download=False) or {}
    tracks = []
    for entry in info.get("entries") or []:
        if not entry or not entry.get("title") or entry.get("title") in ("[Private video]", "[Deleted video]"):
            continue
        uploader = entry.get("uploader") or entry.get("channel")
        tracks.append({
            "title": entry["title"],
            "artists": [uploader] if uploader else [],
            "album": None,
            "duration": entry.get("duration"),
            # Adresse de la page du morceau (pas celle du flux audio, qui expire).
            "url": entry.get("webpage_url") or entry.get("url"),
        })
    return {"name": info.get("title") or "Playlist", "tracks": tracks}


def read_playlist(url: str) -> tuple[str, dict]:
    """Retourne (service, {"name", "tracks"})."""
    service = detect_service(url)
    if service == "spotify":
        from spotify.api import get_playlist
    elif service == "deezer":
        from deezer.api import get_playlist
    elif service == "applemusic":
        from applemusic.api import get_playlist
    elif service in DIRECT:
        get_playlist = _read_with_ytdlp
    else:
        raise ValueError("Lien non reconnu (Spotify, Deezer, Apple Music, SoundCloud ou YouTube).")
    playlist = get_playlist(url)
    if not playlist["tracks"]:
        raise RuntimeError("Aucun titre trouvé dans cette playlist.")
    return service, playlist


def read_excel(data: bytes, sheet: str, column: str, first_row: int) -> list[dict]:
    """Lit une colonne de titres (texte libre « Titre Artiste ») dans un fichier Excel."""
    import io
    import openpyxl
    from openpyxl.utils import column_index_from_string
    wb = openpyxl.load_workbook(io.BytesIO(data), read_only=True, data_only=True)
    if sheet not in wb.sheetnames:
        raise ValueError(f"Feuille « {sheet} » introuvable.")
    col = column_index_from_string(column.strip().upper() or "A")
    tracks = []
    for row in wb[sheet].iter_rows(min_row=max(1, first_row), min_col=col, max_col=col, values_only=True):
        value = row[0]
        if value is not None and str(value).strip():
            tracks.append({"query": str(value).strip()})
    return tracks


def excel_sheets(data: bytes) -> list[str]:
    import io
    import openpyxl
    return openpyxl.load_workbook(io.BytesIO(data), read_only=True).sheetnames
