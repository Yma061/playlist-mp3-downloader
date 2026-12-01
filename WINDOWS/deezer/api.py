import re

import requests

_API = "https://api.deezer.com"


def playlist_id_from_url(value: str) -> str:
    """Accepte un ID, un lien deezer.com/…/playlist/<id> ou un lien court de partage."""
    value = value.strip()
    if value.isdigit():
        return value
    match = re.search(r"playlist/(\d+)", value)
    if not match and re.search(r"(deezer\.page\.link|link\.deezer\.com|dzr\.page\.link)", value):
        # Lien court de l'app Deezer : on suit la redirection jusqu'à la vraie page.
        final = requests.get(value, timeout=15, allow_redirects=True).url
        match = re.search(r"playlist/(\d+)", final)
    if not match:
        raise ValueError("Lien de playlist Deezer invalide.")
    return match.group(1)


def get_playlist(url_or_id: str) -> dict:
    """Retourne {"name": str, "tracks": [{title, artists, album, duration}]}."""
    playlist_id = playlist_id_from_url(url_or_id)
    info = requests.get(f"{_API}/playlist/{playlist_id}", timeout=15).json()
    if "error" in info:
        raise RuntimeError("Playlist Deezer introuvable (privée ou supprimée ?).")

    tracks, next_url = [], info["tracklist"]
    while next_url:
        page = requests.get(next_url, timeout=15).json()
        for track in page.get("data", []):
            tracks.append({
                "title": track["title"],
                "artists": [track["artist"]["name"]],
                "album": (track.get("album") or {}).get("title"),
                "duration": track.get("duration") or None,
            })
        next_url = page.get("next")
    return {"name": info.get("title") or f"Deezer {playlist_id}", "tracks": tracks}


def get_tracks(playlist_id: str) -> list[str]:
    """Retourne la liste « Titre Artiste » d'une playlist Deezer publique."""
    return [f"{t['title']} {t['artists'][0]}" for t in get_playlist(playlist_id)["tracks"]]
