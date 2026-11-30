"""
Lecture d'une playlist Spotify publique, sans compte développeur ni clé API.

1. La page publique du lecteur intégrable (open.spotify.com/embed/playlist/<id>)
   contient, dans un bloc JSON « __NEXT_DATA__ », le nom de la playlist, ses
   premiers titres et un jeton d'accès anonyme temporaire.
2. Ce jeton permet d'interroger l'API du lecteur web pour récupérer la liste
   complète, page par page.
3. Si l'étape 2 échoue (Spotify a changé son lecteur), on se contente des
   titres présents dans la page embed (environ 100).
"""
import json
import re

import requests

_UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
       "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
_EMBED_URL = "https://open.spotify.com/embed/playlist/{}"
_WEB_API = "https://api-partner.spotify.com/pathfinder/v1/query"
# Empreinte de la requête « fetchPlaylist » du lecteur web. À mettre à jour si
# Spotify répond « PersistedQueryNotFound ».
_FETCH_PLAYLIST_HASH = "a65e12194ed5fc443a1cdebed5fabe33ca5b07b987185d63c72483867ad13cb4"
_PAGE_SIZE = 100


def playlist_id_from_url(url: str) -> str:
    match = re.search(r"playlist[/:]([A-Za-z0-9]{22})", url)
    if not match:
        raise ValueError("URL de playlist Spotify invalide.")
    return match.group(1)


def _read_embed(playlist_id: str) -> dict:
    resp = requests.get(
        _EMBED_URL.format(playlist_id),
        headers={"User-Agent": _UA, "Accept-Language": "en-US,en;q=0.9"},
        timeout=15,
    )
    resp.raise_for_status()
    match = re.search(r'<script[^>]*id="__NEXT_DATA__"[^>]*>(.*?)</script>',
                      resp.text, re.DOTALL)
    if not match:
        raise RuntimeError("Page Spotify illisible (format inattendu).")
    return json.loads(match.group(1))


def _dig(data, *path):
    for key in path:
        if not isinstance(data, dict) or key not in data:
            return None
        data = data[key]
    return data


def _tracks_from_embed(entity: dict) -> list[dict]:
    tracks = []
    for item in entity.get("trackList") or []:
        title = item.get("title")
        if not title:
            continue
        artists = [a.strip() for a in (item.get("subtitle") or "").split(",") if a.strip()]
        tracks.append({
            "title": title,
            "artists": artists,
            "album": None,
            "duration": (item.get("duration") or 0) / 1000 or None,
        })
    return tracks


def _web_api_page(playlist_id: str, token: str, offset: int) -> dict:
    resp = requests.get(
        _WEB_API,
        params={
            "operationName": "fetchPlaylist",
            "variables": json.dumps({
                "uri": f"spotify:playlist:{playlist_id}",
                "offset": offset,
                "limit": _PAGE_SIZE,
                "enableWatchFeedEntrypoint": False,
            }),
            "extensions": json.dumps({
                "persistedQuery": {"version": 1, "sha256Hash": _FETCH_PLAYLIST_HASH},
            }),
        },
        headers={
            "Authorization": f"Bearer {token}",
            "User-Agent": _UA,
            "app-platform": "WebPlayer",
        },
        timeout=15,
    )
    resp.raise_for_status()
    content = _dig(resp.json(), "data", "playlistV2", "content")
    if content is None:
        raise RuntimeError("Réponse Spotify inattendue.")
    return content


def _tracks_from_web_api(playlist_id: str, token: str) -> list[dict]:
    tracks, offset, total = [], 0, None
    while total is None or offset < total:
        content = _web_api_page(playlist_id, token, offset)
        total = content.get("totalCount") or 0
        items = content.get("items") or []
        if not items:
            break
        for item in items:
            data = _dig(item, "itemV2", "data") or {}
            if not data.get("name"):
                continue  # titre supprimé, épisode de podcast…
            tracks.append({
                "title": data["name"],
                "artists": [a["profile"]["name"]
                            for a in _dig(data, "artists", "items") or []
                            if _dig(a, "profile", "name")],
                "album": _dig(data, "albumOfTrack", "name"),
                "duration": (_dig(data, "trackDuration", "totalMilliseconds") or 0) / 1000 or None,
            })
        offset += len(items)
    return tracks


def get_playlist(playlist_url: str) -> dict:
    """Retourne {"name": str, "tracks": [{title, artists, album, duration}]}."""
    playlist_id = playlist_id_from_url(playlist_url)
    payload = _read_embed(playlist_id)
    entity = (_dig(payload, "props", "pageProps", "state", "data", "entity")
              or _dig(payload, "props", "pageProps", "entity") or {})
    if not entity:
        raise RuntimeError("Playlist Spotify introuvable (privée ou supprimée ?).")
    token = _dig(payload, "props", "pageProps", "state", "settings", "session", "accessToken")

    tracks = []
    if token:
        try:
            tracks = _tracks_from_web_api(playlist_id, token)
        except Exception as e:
            print(f"  Liste complète indisponible ({e}), repli sur la page embed.")
    if not tracks:
        tracks = _tracks_from_embed(entity)

    return {"name": entity.get("name") or entity.get("title") or "Spotify", "tracks": tracks}


def get_tracks(playlist_url: str) -> list[str]:
    """Retourne la liste « Titre Artiste » d'une playlist Spotify publique."""
    tracks = get_playlist(playlist_url)["tracks"]
    return [f"{t['title']} {t['artists'][0]}" if t["artists"] else t["title"] for t in tracks]
