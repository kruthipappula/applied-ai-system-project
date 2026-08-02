import csv
import logging
from collections import Counter
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass

logger = logging.getLogger(__name__)

@dataclass
class Song:
    """
    Represents a song and its attributes.
    Required by tests/test_recommender.py
    """
    id: int
    title: str
    artist: str
    genre: str
    mood: str
    energy: float
    tempo_bpm: float
    valence: float
    danceability: float
    acousticness: float

@dataclass
class UserProfile:
    """
    Represents a user's taste preferences.
    Required by tests/test_recommender.py
    """
    favorite_genre: str
    favorite_mood: str
    target_energy: float
    likes_acoustic: bool

GENRE_BONUS = 2.0
MOOD_BONUS = 1.0
ENERGY_WEIGHT = 1.0
DANCEABILITY_WEIGHT = 0.5
ACOUSTICNESS_WEIGHT = 0.25
TEMPO_WEIGHT = 0.5
TEMPO_SCALE_BPM = 60.0

# Bonuses applied on top of score_song() when building a "next song" pick
# from listening history and the previously played song.
HISTORY_GENRE_BONUS = 0.5
HISTORY_MOOD_BONUS = 0.25
PREVIOUS_SONG_GENRE_BONUS = 0.75
PREVIOUS_SONG_ARTIST_BONUS = 0.5

REQUIRED_SONG_FIELDS = {
    "id", "title", "artist", "genre", "mood",
    "energy", "tempo_bpm", "danceability", "acousticness",
}
NUMERIC_PREF_FIELDS = {
    "energy", "tempo_bpm", "danceability", "acousticness",
    "valence", "instrumentalness",
}


def _closeness(value: float, target: float, scale: float = 1.0) -> float:
    """Returns a 0-1 similarity score that decays linearly as value diverges from target."""
    return max(0.0, 1.0 - abs(value - target) / scale)


class Recommender:
    """
    OOP implementation of the recommendation logic.
    Required by tests/test_recommender.py
    """
    def __init__(self, songs: List[Song]):
        self.songs = songs

    def _score(self, user: UserProfile, song: Song) -> Tuple[float, List[str]]:
        """Scores a song against a user's preferences and lists the reasons behind the score."""
        score = 0.0
        reasons = []

        if song.genre == user.favorite_genre:
            score += GENRE_BONUS
            reasons.append(f"genre matched ({song.genre})")

        if song.mood == user.favorite_mood:
            score += MOOD_BONUS
            reasons.append(f"mood matched ({song.mood})")

        energy_sim = _closeness(song.energy, user.target_energy)
        score += energy_sim * ENERGY_WEIGHT
        if energy_sim >= 0.8:
            reasons.append("energy was close to your target")

        if user.likes_acoustic:
            acoustic_component = song.acousticness
        else:
            acoustic_component = 1.0 - song.acousticness
        score += acoustic_component * ACOUSTICNESS_WEIGHT
        if acoustic_component >= 0.8:
            reasons.append("acoustic level matched your preference")

        return score, reasons

    def recommend(self, user: UserProfile, k: int = 5) -> List[Song]:
        scored = [(song, self._score(user, song)[0]) for song in self.songs]
        scored.sort(key=lambda item: item[1], reverse=True)
        return [song for song, _ in scored[:k]]

    def explain_recommendation(self, user: UserProfile, song: Song) -> str:
        score, reasons = self._score(user, song)
        if not reasons:
            return f"{song.title} scored {score:.2f}, with no strong matches to your preferences."
        return f"{song.title} scored {score:.2f} because " + "; ".join(reasons) + "."

def load_songs(csv_path: str) -> List[Dict]:
    """
    Loads songs from a CSV file.
    Required by src/main.py
    """
    int_fields = {"id"}
    float_fields = {
        "energy", "tempo_bpm", "valence", "danceability",
        "acousticness", "speechiness", "instrumentalness",
    }

    songs = []
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            for field in int_fields:
                if field in row and row[field] != "":
                    row[field] = int(row[field])
            for field in float_fields:
                if field in row and row[field] != "":
                    row[field] = float(row[field])
            songs.append(row)
    return songs

def score_song(user_prefs: Dict, song: Dict) -> Tuple[float, List[str]]:
    """
    Scores a single song against user preferences.
    Required by recommend_songs() and src/main.py
    """
    score = 0.0
    reasons = []

    if "genre" in user_prefs and song.get("genre") == user_prefs["genre"]:
        score += GENRE_BONUS
        reasons.append(f"genre match (+{GENRE_BONUS:.1f})")

    if "mood" in user_prefs and song.get("mood") == user_prefs["mood"]:
        score += MOOD_BONUS
        reasons.append(f"mood match (+{MOOD_BONUS:.1f})")

    if "energy" in user_prefs and "energy" in song:
        energy_sim = _closeness(song["energy"], user_prefs["energy"])
        energy_points = energy_sim * ENERGY_WEIGHT
        score += energy_points
        if energy_sim >= 0.8:
            reasons.append(f"energy closeness (+{energy_points:.2f})")

    if "danceability" in user_prefs and "danceability" in song:
        dance_sim = _closeness(song["danceability"], user_prefs["danceability"])
        dance_points = dance_sim * DANCEABILITY_WEIGHT
        score += dance_points
        if dance_sim >= 0.8:
            reasons.append(f"danceability closeness (+{dance_points:.2f})")

    if "acousticness" in user_prefs and "acousticness" in song:
        acoustic_sim = _closeness(song["acousticness"], user_prefs["acousticness"])
        acoustic_points = acoustic_sim * ACOUSTICNESS_WEIGHT
        score += acoustic_points
        if acoustic_sim >= 0.8:
            reasons.append(f"acousticness closeness (+{acoustic_points:.2f})")

    if "tempo_bpm" in user_prefs and "tempo_bpm" in song:
        tempo_sim = _closeness(song["tempo_bpm"], user_prefs["tempo_bpm"], scale=TEMPO_SCALE_BPM)
        tempo_points = tempo_sim * TEMPO_WEIGHT
        score += tempo_points
        if tempo_sim >= 0.8:
            reasons.append(f"tempo closeness (+{tempo_points:.2f})")

    return score, reasons

def validate_songs(songs: List[Dict]) -> None:
    """
    Raises ValueError if the catalog is empty or a song is missing a field
    the scoring logic depends on. Does not validate feature *ranges* --
    out-of-range values are handled by _closeness()'s clamp, not rejected.
    """
    if not songs:
        raise ValueError("Song catalog is empty -- cannot generate recommendations.")
    for song in songs:
        missing = REQUIRED_SONG_FIELDS - song.keys()
        if missing:
            raise ValueError(f"Song {song.get('id', '?')!r} is missing required fields: {sorted(missing)}")


def validate_user_prefs(user_prefs: Dict) -> None:
    """Raises TypeError if user_prefs isn't a dict or a numeric preference isn't numeric."""
    if not isinstance(user_prefs, dict):
        raise TypeError(f"user_prefs must be a dict, got {type(user_prefs).__name__}")
    for field in NUMERIC_PREF_FIELDS & user_prefs.keys():
        value = user_prefs[field]
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError(f"user_prefs[{field!r}] must be numeric, got {type(value).__name__}")


def retrieve_candidates(user_prefs: Dict, songs: List[Dict]) -> Tuple[List[Dict], bool]:
    """
    Retrieval step, run before scoring: filters the full catalog down to
    songs matching the user's preferred genre OR mood. This is the "R" in
    the RAG-style pipeline -- it narrows what score_song() has to evaluate
    before Claude ever sees anything.

    Falls back to the full catalog (returning used_fallback=True) when no
    genre/mood preference is given, or when neither preference matches any
    song, so a narrow/unusual taste profile never yields zero candidates.

    Returns (candidates, used_fallback).
    """
    genre = user_prefs.get("genre")
    mood = user_prefs.get("mood")

    if genre is None and mood is None:
        logger.info(
            "Retrieval: no genre/mood preference given -- using full catalog "
            "(catalog_size=%d, retrieved=%d, fallback=True)",
            len(songs), len(songs),
        )
        return songs, True

    matches = [
        song for song in songs
        if (genre is not None and song.get("genre") == genre)
        or (mood is not None and song.get("mood") == mood)
    ]

    if not matches:
        logger.info(
            "Retrieval: no songs matched genre=%r or mood=%r -- falling back "
            "to full catalog (catalog_size=%d, retrieved=%d, fallback=True)",
            genre, mood, len(songs), len(songs),
        )
        return songs, True

    logger.info(
        "Retrieval: matched genre=%r or mood=%r "
        "(catalog_size=%d, retrieved=%d, fallback=False)",
        genre, mood, len(songs), len(matches),
    )
    return matches, False


def recommend_songs(
    user_prefs: Dict,
    songs: List[Dict],
    k: int = 5,
    history_ids: Optional[List[int]] = None,
    previous_song_id: Optional[int] = None,
    cooldown_ids: Optional[List[int]] = None,
) -> List[Tuple[Dict, float, str]]:
    """
    Functional implementation of the recommendation logic.
    Required by src/main.py

    Pipeline: retrieve_candidates() narrows the full catalog to genre/mood
    matches (or falls back to the full catalog) -> cooldown exclusion ->
    score_song() + history/previous-song bonuses -> sort -> top-k. Only the
    retrieved (and non-cooldown) candidates are ever scored.

    history_ids, previous_song_id, and cooldown_ids are all optional so
    existing one-shot callers (top-k from taste profile alone) are unaffected:
    - cooldown_ids: song ids excluded outright (recent-repeat avoidance).
    - history_ids: song ids played earlier in the session; songs whose
      genre/mood are common in this history get a small affinity bonus.
    - previous_song_id: the single most recently played song; songs sharing
      its genre or artist get a small continuity bonus.
    """
    if k <= 0:
        raise ValueError(f"k must be a positive integer, got {k}")
    validate_user_prefs(user_prefs)
    validate_songs(songs)

    retrieved, used_fallback = retrieve_candidates(user_prefs, songs)

    cooldown_ids = set(cooldown_ids or [])
    candidates = [song for song in retrieved if song.get("id") not in cooldown_ids]
    if not candidates:
        logger.warning(
            "All %d retrieved candidate(s) are on cooldown -- no candidates available",
            len(retrieved),
        )
        return []

    by_id = {song.get("id"): song for song in songs}
    history_songs = [by_id[sid] for sid in (history_ids or []) if sid in by_id]
    genre_history = Counter(s.get("genre") for s in history_songs)
    mood_history = Counter(s.get("mood") for s in history_songs)
    previous_song = by_id.get(previous_song_id) if previous_song_id is not None else None

    genre_counts = Counter(song.get("genre") for song in candidates)
    mood_counts = Counter(song.get("mood") for song in candidates)

    scored = []
    for song in candidates:
        score, reasons = score_song(user_prefs, song)

        if history_songs and genre_history[song.get("genre")]:
            bonus = HISTORY_GENRE_BONUS * genre_history[song.get("genre")] / len(history_songs)
            score += bonus
            reasons.append(f"matches a genre from your recent listening (+{bonus:.2f})")

        if history_songs and mood_history[song.get("mood")]:
            bonus = HISTORY_MOOD_BONUS * mood_history[song.get("mood")] / len(history_songs)
            score += bonus
            reasons.append(f"matches a mood from your recent listening (+{bonus:.2f})")

        if previous_song is not None:
            if song.get("genre") == previous_song.get("genre"):
                score += PREVIOUS_SONG_GENRE_BONUS
                reasons.append(f"continues the {song.get('genre')} genre from the previous song (+{PREVIOUS_SONG_GENRE_BONUS:.2f})")
            if song.get("artist") == previous_song.get("artist"):
                score += PREVIOUS_SONG_ARTIST_BONUS
                reasons.append(f"same artist as the previous song (+{PREVIOUS_SONG_ARTIST_BONUS:.2f})")

        if genre_counts[song.get("genre")] == 1 and any(r.startswith("genre match") for r in reasons):
            reasons.append("only song in this genre - limited variety")
        if mood_counts[song.get("mood")] == 1 and any(r.startswith("mood match") for r in reasons):
            reasons.append("only song with this mood - limited variety")

        explanation = "; ".join(reasons) if reasons else "no strong matches to your preferences"
        scored.append((song, score, explanation))

    logger.info(
        "Scored %d candidate(s) for k=%d (retrieval_fallback=%s, %d excluded by cooldown, "
        "%d in history, previous_song_id=%s)",
        len(candidates), k, used_fallback, len(retrieved) - len(candidates), len(history_songs), previous_song_id,
    )

    return sorted(scored, key=lambda item: item[1], reverse=True)[:k]
