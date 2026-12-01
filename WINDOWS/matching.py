"""
Trouve la bonne vidéo YouTube pour un morceau, sans clé API ni quota.

La recherche se fait sur YouTube Music (ytmusicapi, sans compte), qui renvoie
les pistes audio officielles plutôt que des clips ou des reprises. Chaque
résultat reçoit un score :
  - ressemblance du titre et de l'artiste avec le morceau recherché ;
  - écart de durée, quand la durée d'origine est connue (Spotify, Deezer) ;
  - pénalité pour les versions live, karaoké, reprise, remix… sauf si le
    morceau recherché en est une.
Le meilleur résultat au-dessus du seuil est retenu ; sinon on renvoie None et
l'appelant se rabat sur une recherche YouTube classique.
"""
import re
import threading
import unicodedata
from difflib import SequenceMatcher

_VARIANT_WORDS = (
    "live", "karaoke", "cover", "remix", "instrumental", "acoustic", "acoustique",
    "sped up", "slowed", "nightcore", "8d", "reverb", "lyrics", "paroles", "letra",
    "legendado", "tribute", "bootleg", "mashup", "extended", "piano version",
    "classic version", "re recorded", "rerecorded", "backing track", "guitar",
    "tabs", "drum", "tutorial", "reaction", "originally performed",
    "in the style of", "made famous", "sub espanol",
)
_MIN_SCORE = 0.55
_GOOD_SCORE = 1.05

_client = None
_client_lock = threading.Lock()


def _ytmusic():
    global _client
    if _client is None:
        with _client_lock:
            if _client is None:
                from ytmusicapi import YTMusic
                _client = YTMusic()
    return _client


def _normalize(text: str) -> str:
    text = unicodedata.normalize("NFKD", text or "")
    text = "".join(c for c in text if not unicodedata.combining(c)).lower()
    text = re.sub(r"\b(feat|ft|featuring)\b\.?", " ", text)
    text = re.sub(r"[^a-z0-9]+", " ", text)
    return " ".join(text.split())


def _strip_decorations(title: str) -> str:
    """« Titre (Remastered 2011) - Radio Edit » → « Titre »."""
    title = re.sub(r"[(\[].*?[)\]]", " ", title or "")
    return title.split(" - ")[0]


def _similarity(a: str, b: str) -> float:
    a, b = _normalize(a), _normalize(b)
    if not a or not b:
        return 0.0
    if a == b:
        return 1.0
    ratio = SequenceMatcher(None, a, b).ratio()
    # Un titre entièrement contenu dans l'autre compte comme très proche.
    if a in b or b in a:
        ratio = max(ratio, 0.85)
    return ratio


def _token_overlap(query: str, candidate: str) -> float:
    q, c = set(_normalize(query).split()), set(_normalize(candidate).split())
    if not q:
        return 0.0
    return len(q & c) / len(q)


def _variant_penalty(source_text: str, candidate_title: str) -> float:
    source, cand = _normalize(source_text), _normalize(candidate_title)
    penalty = 0.0
    for word in _VARIANT_WORDS:
        pattern = rf"\b{re.escape(word)}\b"
        if re.search(pattern, cand) and not re.search(pattern, source):
            penalty += 0.4
    return penalty


def _score(result: dict, *, query, title, artists, duration, album) -> float:
    cand_title = result.get("title") or ""
    cand_artists = [a.get("name", "") for a in result.get("artists") or []]
    cand_duration = result.get("duration_seconds")

    if title:
        title_score = max(_similarity(title, cand_title),
                          _similarity(_strip_decorations(title), _strip_decorations(cand_title)))
        if artists:
            artist_score = max((_similarity(a, c) for a in artists for c in cand_artists),
                               default=0.0)
            # L'artiste est parfois écrit dans le titre de la vidéo.
            if artist_score < 0.8 and any(_normalize(a) in _normalize(cand_title) for a in artists):
                artist_score = 0.8
            if artist_score < 0.5:
                return 0.0  # autre artiste : reprise ou homonyme
        else:
            artist_score = 0.5
        score = 0.55 * title_score + 0.45 * artist_score
        source_text = f"{title} {album or ''}"
    else:
        score = _token_overlap(query, f"{cand_title} {' '.join(cand_artists)}")
        # Texte libre « Titre Artiste » : l'artiste du résultat doit figurer
        # dans la recherche, sinon c'est souvent un homonyme ou une reprise.
        norm_query = f" {_normalize(query)} "
        if not any(f" {_normalize(a)} " in norm_query for a in cand_artists if _normalize(a)):
            score -= 0.25
        source_text = query

    if duration and cand_duration:
        gap = abs(duration - cand_duration)
        if gap > 30:
            return 0.0
        score += 0.15 * (1 - gap / 30)

    if album and _similarity(album, (result.get("album") or {}).get("name", "")) > 0.8:
        score += 0.05

    # Le nom de la chaîne trahit aussi les reprises (« … Karaoke Band »).
    return score - _variant_penalty(source_text, f"{cand_title} {' '.join(cand_artists)}")


def _search(query: str, kind: str) -> list[dict]:
    try:
        return _ytmusic().search(query, filter=kind, limit=10) or []
    except Exception as e:
        print(f"  Recherche YouTube Music impossible ({e}).")
        return []


def find_video_id(query: str = None, *, title: str = None, artists: list = None,
                  duration: float = None, album: str = None) -> str | None:
    """
    Renvoie l'identifiant de la meilleure vidéo YouTube, ou None.

    Donner soit `query` (texte libre, ex. « Titre Artiste » d'un Excel), soit
    `title` + `artists` (+ `duration`, `album` si connus) pour un meilleur tri.
    """
    if title:
        query = f"{title} {' '.join((artists or [])[:2])}".strip()
    if not query:
        return None
    criteria = dict(query=query, title=title, artists=artists or [],
                    duration=duration, album=album)

    best_id, best_score = None, _MIN_SCORE
    for kind in ("songs", "videos"):
        for result in _search(query, kind):
            if not result.get("videoId"):
                continue
            score = _score(result, **criteria)
            if kind == "videos":
                score -= 0.05  # une piste audio officielle reste préférable
            if score > best_score:
                best_id, best_score = result["videoId"], score
        # Une piste audio quasi parfaite suffit ; sinon on compare aussi
        # avec les vidéos (certains titres n'existent qu'en clip officiel).
        if best_score >= _GOOD_SCORE:
            break
    return best_id


def find_video_url(query: str = None, **track) -> str | None:
    video_id = find_video_id(query, **track)
    return f"https://www.youtube.com/watch?v={video_id}" if video_id else None


def track_label(track) -> str:
    """Texte affichable pour un morceau donné en chaîne ou en dict."""
    if isinstance(track, str):
        return track
    if track.get("query"):
        return track["query"]
    artists = track.get("artists") or []
    return f"{track['title']} - {artists[0]}" if artists else track["title"]


def find_for_track(track) -> str | None:
    """find_video_id pour un morceau donné en chaîne ou en dict."""
    if isinstance(track, str):
        return find_video_id(track)
    if track.get("query"):
        return find_video_id(track["query"])
    return find_video_id(title=track.get("title"), artists=track.get("artists"),
                         duration=track.get("duration"), album=track.get("album"))
