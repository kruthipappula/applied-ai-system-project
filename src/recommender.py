import csv
from collections import Counter
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass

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

def recommend_songs(user_prefs: Dict, songs: List[Dict], k: int = 5) -> List[Tuple[Dict, float, str]]:
    """
    Functional implementation of the recommendation logic.
    Required by src/main.py
    """
    genre_counts = Counter(song.get("genre") for song in songs)
    mood_counts = Counter(song.get("mood") for song in songs)

    scored = []
    for song in songs:
        score, reasons = score_song(user_prefs, song)

        if genre_counts[song.get("genre")] == 1 and any(r.startswith("genre match") for r in reasons):
            reasons.append("only song in this genre - limited variety")
        if mood_counts[song.get("mood")] == 1 and any(r.startswith("mood match") for r in reasons):
            reasons.append("only song with this mood - limited variety")

        explanation = "; ".join(reasons) if reasons else "no strong matches to your preferences"
        scored.append((song, score, explanation))

    return sorted(scored, key=lambda item: item[1], reverse=True)[:k]
