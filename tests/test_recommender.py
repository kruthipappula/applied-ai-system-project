import pytest

from src.recommender import (
    Song,
    UserProfile,
    Recommender,
    recommend_songs,
    retrieve_candidates,
    validate_songs,
    validate_user_prefs,
    HISTORY_GENRE_BONUS,
    HISTORY_MOOD_BONUS,
    PREVIOUS_SONG_GENRE_BONUS,
    PREVIOUS_SONG_ARTIST_BONUS,
)

def make_small_recommender() -> Recommender:
    songs = [
        Song(
            id=1,
            title="Test Pop Track",
            artist="Test Artist",
            genre="pop",
            mood="happy",
            energy=0.8,
            tempo_bpm=120,
            valence=0.9,
            danceability=0.8,
            acousticness=0.2,
        ),
        Song(
            id=2,
            title="Chill Lofi Loop",
            artist="Test Artist",
            genre="lofi",
            mood="chill",
            energy=0.4,
            tempo_bpm=80,
            valence=0.6,
            danceability=0.5,
            acousticness=0.9,
        ),
    ]
    return Recommender(songs)


def test_recommend_returns_songs_sorted_by_score():
    user = UserProfile(
        favorite_genre="pop",
        favorite_mood="happy",
        target_energy=0.8,
        likes_acoustic=False,
    )
    rec = make_small_recommender()
    results = rec.recommend(user, k=2)

    assert len(results) == 2
    # Starter expectation: the pop, happy, high energy song should score higher
    assert results[0].genre == "pop"
    assert results[0].mood == "happy"


def test_explain_recommendation_returns_non_empty_string():
    user = UserProfile(
        favorite_genre="pop",
        favorite_mood="happy",
        target_energy=0.8,
        likes_acoustic=False,
    )
    rec = make_small_recommender()
    song = rec.songs[0]

    explanation = rec.explain_recommendation(user, song)
    assert isinstance(explanation, str)
    assert explanation.strip() != ""


# --- Tests for the functional API (recommend_songs / score_song), which is
# what src/main.py actually calls at runtime. ---------------------------------

def _song(id, artist="Artist1", genre="pop", mood="happy", **overrides):
    base = {
        "id": id,
        "title": f"Song {id}",
        "artist": artist,
        "genre": genre,
        "mood": mood,
        "energy": 0.5,
        "tempo_bpm": 100.0,
        "danceability": 0.5,
        "acousticness": 0.5,
    }
    base.update(overrides)
    return base


def test_recommend_songs_excludes_cooldown_ids():
    songs = [_song(1), _song(2), _song(3)]
    results = recommend_songs({}, songs, k=3, cooldown_ids=[1])
    result_ids = {song["id"] for song, _, _ in results}
    assert 1 not in result_ids
    assert result_ids == {2, 3}


def test_recommend_songs_all_songs_on_cooldown_returns_empty():
    songs = [_song(1), _song(2)]
    results = recommend_songs({}, songs, k=2, cooldown_ids=[1, 2])
    assert results == []


def test_recommend_songs_history_genre_bonus_boosts_matching_songs():
    history_source = _song(1, genre="lofi", mood="chill")
    matches_history = _song(2, genre="lofi", mood="upbeat")
    no_history_match = _song(3, genre="pop", mood="happy")
    songs = [history_source, matches_history, no_history_match]

    results = recommend_songs({}, songs, k=3, history_ids=[1])
    scores = {song["id"]: score for song, score, _ in results}

    assert scores[2] == pytest.approx(HISTORY_GENRE_BONUS)
    assert scores[3] == 0.0


def test_recommend_songs_history_mood_bonus_boosts_matching_songs():
    history_source = _song(1, genre="jazz", mood="chill")
    matches_mood_only = _song(2, genre="classical", mood="chill")
    songs = [history_source, matches_mood_only]

    results = recommend_songs({}, songs, k=2, history_ids=[1])
    scores = {song["id"]: score for song, score, _ in results}

    assert scores[2] == pytest.approx(HISTORY_MOOD_BONUS)


def test_recommend_songs_previous_song_genre_bonus():
    previous = _song(1, artist="Artist1", genre="pop")
    same_genre = _song(2, artist="Artist2", genre="pop")
    songs = [previous, same_genre]

    results = recommend_songs({}, songs, k=2, previous_song_id=1)
    scores = {song["id"]: score for song, score, _ in results}

    assert scores[2] == pytest.approx(PREVIOUS_SONG_GENRE_BONUS)


def test_recommend_songs_previous_song_artist_bonus():
    previous = _song(1, artist="Artist1", genre="pop")
    same_artist = _song(2, artist="Artist1", genre="rock")
    songs = [previous, same_artist]

    results = recommend_songs({}, songs, k=2, previous_song_id=1)
    scores = {song["id"]: score for song, score, _ in results}

    assert scores[2] == pytest.approx(PREVIOUS_SONG_ARTIST_BONUS)


def test_recommend_songs_raises_on_empty_catalog():
    with pytest.raises(ValueError):
        recommend_songs({}, [], k=5)


def test_recommend_songs_raises_on_song_missing_required_field():
    incomplete_song = _song(1)
    del incomplete_song["genre"]
    with pytest.raises(ValueError):
        recommend_songs({}, [incomplete_song], k=1)


def test_recommend_songs_raises_on_non_positive_k():
    with pytest.raises(ValueError):
        recommend_songs({}, [_song(1)], k=0)


def test_validate_user_prefs_rejects_non_dict():
    with pytest.raises(TypeError):
        validate_user_prefs(["genre", "pop"])


def test_validate_user_prefs_rejects_non_numeric_field():
    with pytest.raises(TypeError):
        validate_user_prefs({"energy": "high"})


def test_validate_user_prefs_rejects_bool_for_numeric_field():
    with pytest.raises(TypeError):
        validate_user_prefs({"energy": True})


def test_validate_user_prefs_allows_out_of_range_numeric_values():
    # Out-of-range values are handled by _closeness()'s clamp, not rejected
    # by validation -- this mirrors main.py's "Out-of-Range Extreme" profile.
    validate_user_prefs({"energy": -1.0, "tempo_bpm": 500, "danceability": 2.0})


def test_validate_songs_rejects_empty_catalog():
    with pytest.raises(ValueError):
        validate_songs([])


def test_validate_songs_rejects_missing_field():
    incomplete_song = _song(1)
    del incomplete_song["acousticness"]
    with pytest.raises(ValueError):
        validate_songs([incomplete_song])


# --- Tests for the retrieval step (retrieve_candidates), run before scoring. -

def test_retrieve_candidates_filters_by_genre():
    pop_song = _song(1, genre="pop", mood="happy")
    lofi_song = _song(2, genre="lofi", mood="chill")
    other_pop_song = _song(3, genre="pop", mood="sad")
    songs = [pop_song, lofi_song, other_pop_song]

    candidates, used_fallback = retrieve_candidates({"genre": "pop"}, songs)

    assert used_fallback is False
    assert {song["id"] for song in candidates} == {1, 3}


def test_retrieve_candidates_filters_by_mood():
    happy_pop = _song(1, genre="pop", mood="happy")
    happy_lofi = _song(2, genre="lofi", mood="happy")
    sad_rock = _song(3, genre="rock", mood="sad")
    songs = [happy_pop, happy_lofi, sad_rock]

    candidates, used_fallback = retrieve_candidates({"mood": "happy"}, songs)

    assert used_fallback is False
    assert {song["id"] for song in candidates} == {1, 2}


def test_retrieve_candidates_falls_back_when_no_match():
    songs = [_song(1, genre="pop", mood="happy"), _song(2, genre="lofi", mood="chill")]

    candidates, used_fallback = retrieve_candidates({"genre": "metal", "mood": "aggressive"}, songs)

    assert used_fallback is True
    assert {song["id"] for song in candidates} == {1, 2}


def test_retrieve_candidates_falls_back_when_no_genre_or_mood_given():
    songs = [_song(1, genre="pop", mood="happy"), _song(2, genre="lofi", mood="chill")]

    candidates, used_fallback = retrieve_candidates({"energy": 0.5}, songs)

    assert used_fallback is True
    assert {song["id"] for song in candidates} == {1, 2}


def test_recommend_songs_only_scores_retrieved_candidates():
    matching_song = _song(1, genre="pop", mood="happy")
    non_matching_song = _song(2, genre="rock", mood="sad")
    songs = [matching_song, non_matching_song]

    results = recommend_songs({"genre": "pop"}, songs, k=5)

    result_ids = {song["id"] for song, _, _ in results}
    assert result_ids == {1}


def test_recommend_songs_applies_cooldown_after_retrieval():
    pop_a = _song(1, genre="pop", mood="happy")
    pop_b = _song(2, genre="pop", mood="sad")
    rock_song = _song(3, genre="rock", mood="sad")
    songs = [pop_a, pop_b, rock_song]

    # Retrieval matches both pop songs; cooldown then excludes one of them.
    results = recommend_songs({"genre": "pop"}, songs, k=5, cooldown_ids=[1])

    result_ids = {song["id"] for song, _, _ in results}
    assert result_ids == {2}
