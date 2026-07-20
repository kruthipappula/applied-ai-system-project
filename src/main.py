"""
Command line runner for the Music Recommender Simulation.

This file helps you quickly run and test your recommender.

You will implement the functions in recommender.py:
- load_songs
- score_song
- recommend_songs
"""

from src.recommender import load_songs, recommend_songs

WIDTH = 60


def print_recommendations(user_prefs: dict, recommendations: list) -> None:
    """
    Renders recommendations as a clean, readable terminal layout:
    title + artist, final score, and the specific reasons behind it.
    """
    if not recommendations:
        print("\nNo recommendations found for this profile.\n")
        return

    profile_summary = ", ".join(f"{key}={value}" for key, value in user_prefs.items())
    header = f"Top {len(recommendations)} Recommendations"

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


def main() -> None:
    songs = load_songs("data/songs.csv")

    # Starter example profile
    user_prefs = {"genre": "pop", "mood": "happy", "energy": 0.8, "tempo_bpm": 120, "danceability": 0.65, "acousticness": 0.1}

    recommendations = recommend_songs(user_prefs, songs, k=5)
    print_recommendations(user_prefs, recommendations)


if __name__ == "__main__":
    main()
