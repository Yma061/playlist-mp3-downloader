import requests
import json
import re
import os
import sys
import time
import socket
from bs4 import BeautifulSoup

MAX_RETRIES = 3

_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "fr-FR,fr;q=0.9,en;q=0.8",
}


def is_connected():
    try:
        socket.setdefaulttimeout(3)
        socket.socket(socket.AF_INET, socket.SOCK_STREAM).connect(("8.8.8.8", 53))
        return True
    except Exception:
        return False


def wait_for_connection(print_fn=print):
    if is_connected():
        return
    print_fn("  Connexion perdue — attente du retour internet...")
    while not is_connected():
        time.sleep(5)
    print_fn("  Connexion rétablie, reprise.")


def _iso_duration(value):
    """« PT3M45S » → 225 secondes."""
    m = re.fullmatch(r"P(?:T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+(?:\.\d+)?)S)?)", value or "")
    if not m:
        return None
    h, mi, se = (float(x) if x else 0 for x in m.groups())
    return h * 3600 + mi * 60 + se or None


def _fetch_page(playlist_url):
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            response = requests.get(playlist_url, headers=_HEADERS, timeout=15)
            if response.status_code == 404:
                raise RuntimeError("Playlist introuvable — vérifiez l'URL.")
            if response.status_code == 403:
                raise RuntimeError("Accès refusé — la playlist est privée ou le lien a expiré.")
            response.raise_for_status()
            return response.content  # octets : BeautifulSoup lit l'encodage UTF-8 de la page
        except RuntimeError:
            raise
        except Exception as e:
            if attempt == MAX_RETRIES:
                raise RuntimeError(f"Impossible d'accéder à la page Apple Music : {e}")
            time.sleep(2)


def _track_lockups(data):
    """Parcourt les données de la page et renvoie les lignes de titres de la playlist."""
    stack = [data]
    while stack:
        node = stack.pop()
        if isinstance(node, dict):
            if node.get("itemKind") == "trackLockup":
                return node.get("items") or []
            stack.extend(node.values())
        elif isinstance(node, list):
            stack.extend(reversed(node))
    return []


def get_playlist(playlist_url):
    """Retourne {"name": str, "tracks": [{title, artists, album, duration}]} (sans clé API)."""
    soup = BeautifulSoup(_fetch_page(playlist_url), "html.parser")

    # Détection d'une page d'erreur Apple Music (playlist privée ou supprimée)
    title_tag = soup.find("title")
    page_title = title_tag.string.lower() if title_tag and title_tag.string else ""
    unavailable_keywords = ("not found", "page not found", "unavailable", "introuvable", "error")
    if any(k in page_title for k in unavailable_keywords):
        raise RuntimeError("Playlist introuvable ou privée — vérifiez que la playlist est bien publique.")

    playlist_name = None
    ld = soup.find("script", type="application/ld+json")
    try:
        playlist_name = json.loads(ld.string).get("name") if ld else None
    except Exception:
        pass

    # Méthode 1 — données du lecteur web (titre, artiste, album et durée)
    server_data = soup.find("script", id="serialized-server-data")
    if server_data and server_data.string:
        try:
            tracks = []
            for item in _track_lockups(json.loads(server_data.string)):
                if not item.get("title"):
                    continue
                artists = [l["title"] for l in item.get("subtitleLinks") or [] if l.get("title")]
                album = next((l["title"] for l in item.get("tertiaryLinks") or [] if l.get("title")), None)
                tracks.append({
                    "title": item["title"],
                    "artists": artists or ([item["artistName"]] if item.get("artistName") else []),
                    "album": re.sub(r" - (Single|EP)$", "", album) if album else None,
                    "duration": (item.get("duration") or 0) / 1000 or None,
                })
            if tracks:
                return {"name": playlist_name or "Apple Music", "tracks": tracks}
        except Exception:
            pass

    # Méthode 2 — JSON-LD structuré
    for script in soup.find_all("script", type="application/ld+json"):
        try:
            data = json.loads(script.string)
            if data.get("@type") != "MusicPlaylist":
                continue
            tracks = []
            for item in data.get("track", []):
                name = item.get("name", "")
                by_artist = item.get("byArtist", {})
                if isinstance(by_artist, list):
                    artists = [a.get("name", "") for a in by_artist if a.get("name")]
                else:
                    artists = [by_artist.get("name")] if by_artist.get("name") else []
                album = item.get("inAlbum")
                if name:
                    tracks.append({
                        "title": name,
                        "artists": artists,
                        "album": album.get("name") if isinstance(album, dict) else None,
                        "duration": _iso_duration(item.get("duration")),
                    })
            if tracks:
                return {"name": data.get("name") or "Apple Music", "tracks": tracks}
        except Exception:
            continue

    # Méthode 3 — Shoebox (ancienne version de la page)
    shoebox = soup.find("script", id=re.compile(r"shoebox-media-api-cache"))
    if shoebox and shoebox.string:
        try:
            data = json.loads(shoebox.string)
            tracks, name = [], None
            for value in data.values():
                try:
                    obj = json.loads(value) if isinstance(value, str) else value
                    for resource in obj.get("data", []):
                        attrs = resource.get("attributes", {})
                        if resource.get("type") == "playlists" and not name:
                            name = attrs.get("name")
                        if resource.get("type") == "songs" and attrs.get("name"):
                            tracks.append({
                                "title": attrs["name"],
                                "artists": [attrs["artistName"]] if attrs.get("artistName") else [],
                                "album": attrs.get("albumName"),
                                "duration": (attrs.get("durationInMillis") or 0) / 1000 or None,
                            })
                except Exception:
                    continue
            if tracks:
                return {"name": name or "Apple Music", "tracks": tracks}
        except Exception:
            pass

    raise RuntimeError(
        "Aucun titre trouvé.\n"
        "Causes possibles :\n"
        "  • La playlist est privée (rendez-la publique dans Apple Music)\n"
        "  • L'URL n'est pas une playlist (vérifiez le lien)\n"
        "  • Apple Music a modifié la structure de sa page (contactez le développeur)"
    )


def get_tracks(playlist_url):
    """Extrait les titres « Titre Artiste » d'une playlist Apple Music publique (sans API key)."""
    return [f"{t['title']} {t['artists'][0]}".strip() if t["artists"] else t["title"]
            for t in get_playlist(playlist_url)["tracks"]]
