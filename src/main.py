"""
Command line runner for the Music Recommender Simulation.

This file helps you quickly run and test your recommender.

You will implement the functions in recommender.py:
- load_songs
- score_song
- recommend_songs
"""

import logging
from collections import deque

from src.recommender import load_songs, recommend_songs
from src import explainer

logging.basicConfig(level=logging.INFO, format="%(levelname)s:%(name)s:%(message)s")
logger = logging.getLogger(__name__)

WIDTH = 60
SESSION_LENGTH = 4
COOLDOWN_WINDOW = 3


def print_recommendations(user_prefs: dict, recommendations: list, label: str = None) -> None:
    """
    Renders recommendations as a clean, readable terminal layout:
    title + artist, final score, and the specific reasons behind it.
    """
    if not recommendations:
        print("\nNo recommendations found for this profile.\n")
        return

    profile_summary = ", ".join(f"{key}={value}" for key, value in user_prefs.items()) or "(no preferences given)"
    header = f"[{label}] " if label else ""
    header += f"Top {len(recommendations)} Recommendations"

    print()
    print("=" * WIDTH)
    print(header.center(WIDTH))
    print("=" * WIDTH)
    print(f"Profile: {profile_summary}")
    print("-" * WIDTH)

    for rank, (song, score, explanation) in enumerate(recommendations, start=1):
        print(f"\n{rank}. {song['title']} - {song['artist']}")
        print(f"   Score: {score:.2f}")
        if explanation and explanation != "no strong matches to your preferences":
            print("   Why:")
            for reason in explanation.split("; "):
                print(f"     * {reason}")
        else:
            print("   Why: no strong matches to your preferences")

    print()
    print("=" * WIDTH)
    print()


def print_session_step(step: int, song: dict, score: float, explanation) -> None:
    """Prints one step of a simulated listening session."""
    print(f"\n{step}. {song['title']} - {song['artist']}")
    print(f"   Score: {score:.2f}")
    reasons = explanation.split("; ") if isinstance(explanation, str) else explanation
    if reasons and reasons != ["no strong matches to your preferences"]:
        print("   Why:")
        for reason in reasons:
            print(f"     * {reason}")
    else:
        print("   Why: no strong matches to your preferences")


def run_session(label: str, user_prefs: dict, songs: list) -> None:
    """
    Simulates a short listening session: each pick considers the taste
    profile, every song played earlier in the session (history_ids), the
    immediately previous song (previous_song_id), and a cooldown window
    (cooldown_ids) that blocks recently played songs from repeating.
    """
    history_ids = []
    cooldown = deque(maxlen=COOLDOWN_WINDOW)
    previous_song_id = None
    session_songs = []

    profile_summary = ", ".join(f"{key}={value}" for key, value in user_prefs.items()) or "(no preferences given)"
    print()
    print("=" * WIDTH)
    print(f"[{label}] Listening Session".center(WIDTH))
    print("=" * WIDTH)
    print(f"Profile: {profile_summary}")
    print("-" * WIDTH)

    for step in range(1, SESSION_LENGTH + 1):
        try:
            top = recommend_songs(
                user_prefs,
                songs,
                k=1,
                history_ids=history_ids,
                previous_song_id=previous_song_id,
                cooldown_ids=list(cooldown),
            )
        except (TypeError, ValueError) as exc:
            logger.error("Stopping session '%s': invalid input (%s)", label, exc)
            break

        if not top:
            logger.info("No candidates left for '%s' after %d song(s)", label, step - 1)
            break

        song, score, reasons = top[0]
        claude_explanations = explainer.explain_recommendations(user_prefs, top)
        explanation = claude_explanations.get(song.get("id"), reasons)

        print_session_step(step, song, score, explanation)

        session_songs.append(song)
        history_ids.append(song["id"])
        cooldown.append(song["id"])
        previous_song_id = song["id"]

    summary = explainer.summarize_session(user_prefs, session_songs)
    if summary:
        print("-" * WIDTH)
        print("Session summary:")
        print(f"  {summary}")

    print()
    print("=" * WIDTH)
    print()


# Distinct "persona" profiles representing realistic, internally-consistent listeners.
SAMPLE_PROFILES = {
    "High-Energy Pop": {
        "genre": "pop", "mood": "happy", "energy": 0.85,
        "tempo_bpm": 125, "danceability": 0.8, "acousticness": 0.05,
    },
    "Chill Lofi": {
        "genre": "lofi", "mood": "chill", "energy": 0.3,
        "tempo_bpm": 70, "danceability": 0.45, "acousticness": 0.8,
    },
    "Deep Intense Rock": {
        "genre": "rock", "mood": "intense", "energy": 0.9,
        "tempo_bpm": 150, "danceability": 0.45, "acousticness": 0.08,
    },
}

# Adversarial / edge-case profiles meant to probe the scoring logic rather than
# represent a plausible listener. Each targets a specific failure mode:
ADVERSARIAL_PROFILES = {
    # Genre/energy say "aggressive metal fan", but mood says the opposite of
    # what that genre usually sounds like. Checks whether the heavier genre
    # bonus silently overrides a conflicting mood signal instead of surfacing
    # the tension to the user.
    "Conflicting Energy vs. Mood": {
        "genre": "metal", "mood": "peaceful", "energy": 0.95,
        "tempo_bpm": 160, "danceability": 0.5, "acousticness": 0.1,
    },
    # Every numeric preference is maxed out simultaneously (max energy,
    # max danceability, max acousticness), a combination unlikely to exist
    # together in any real song. Checks that _closeness degrades gracefully
    # for every song instead of crashing or producing a false "perfect match".
    "Maxed-Out / Unrealistic": {
        "genre": "classical", "mood": "euphoric", "energy": 1.0,
        "tempo_bpm": 200, "danceability": 1.0, "acousticness": 1.0,
    },
    # Genre and mood don't exist anywhere in the catalog (typo/unsupported
    # values). Checks that genre/mood bonuses simply never fire and ranking
    # falls back cleanly to the numeric features instead of erroring.
    "Unknown Genre/Mood": {
        "genre": "k-pop", "mood": "hyped", "energy": 0.7, "tempo_bpm": 128,
    },
    # No preferences at all. Checks that every song scores 0 and the system
    # still returns k results (in whatever stable order) instead of failing.
    "Empty Preferences": {},
    # Genre and mood are aligned with each other (classical/peaceful), so the
    # only tension is genre vs. the numeric energy target. Isolates whether
    # the genre bonus alone can drag a low-energy genre to the top of a
    # high-energy request.
    "Genre vs. Target Energy": {
        "genre": "classical", "mood": "peaceful", "energy": 0.9, "tempo_bpm": 160,
    },
    # Same values as "High-Energy Pop" but capitalized. score_song compares
    # strings with == and never normalizes case, so this silently loses the
    # genre/mood bonus with no error or warning.
    "Case-Sensitivity Trap": {
        "genre": "Pop", "mood": "Happy", "energy": 0.85,
    },
    # Chosen so Sunrise City's energy_sim lands at exactly 0.80, the ">= 0.8"
    # cutoff used to decide whether a "why" reason is shown. Probes the
    # boundary itself rather than a clearly-close or clearly-far value.
    "Boundary Threshold": {
        "energy": 0.62,
    },
    # valence and instrumentalness are real CSV columns but score_song never
    # reads them, so a user who only states these preferences gets "no
    # strong matches" for every song even though they did express a taste.
    "Silently-Ignored Preference": {
        "valence": 0.95, "instrumentalness": 0.9,
    },
    # Values outside any physically meaningful range. Confirms _closeness's
    # max(0.0, ...) clamp floors these to 0 for every song instead of
    # producing negative scores.
    "Out-of-Range Extreme": {
        "energy": -1.0, "tempo_bpm": 500, "danceability": 2.0,
    },
    # Three catalog songs (lofi) all score exactly 2.0 with nothing else to
    # differentiate them. Exposes that ties are broken only by catalog
    # order (stable sort), not by any real signal.
    "Degenerate Tie": {
        "genre": "lofi",
    },
}


def main() -> None:
    songs = load_songs("data/songs.csv")

    # Sample profiles: simulated multi-song sessions showing history, the
    # previous song, and the cooldown window in action.
    for label, user_prefs in SAMPLE_PROFILES.items():
        run_session(label, user_prefs, songs)

    # Adversarial profiles: unchanged one-shot top-k calls, used to probe
    # specific edge cases in the scoring logic (see comments below).
    for label, user_prefs in ADVERSARIAL_PROFILES.items():
        try:
            recommendations = recommend_songs(user_prefs, songs, k=5)
        except (TypeError, ValueError) as exc:
            logger.error("Skipping adversarial profile '%s': invalid input (%s)", label, exc)
            continue

        # Claude only rewrites the explanations for the songs recommend_songs()
        # already selected and ranked; it cannot add, remove, or reorder them.
        claude_explanations = explainer.explain_recommendations(user_prefs, recommendations)
        recommendations = [
            (song, score, claude_explanations.get(song.get("id"), explanation))
            for song, score, explanation in recommendations
        ]

        print_recommendations(user_prefs, recommendations, label=label)


if __name__ == "__main__":
    main()
