# 🎵 Music Recommender Simulation

## Project Summary

In this project you will build and explain a small music recommender system.

Your goal is to:

- Represent songs and a user "taste profile" as data
- Design a scoring rule that turns that data into recommendations
- Evaluate what your system gets right and wrong
- Reflect on how this mirrors real world AI recommenders

Replace this paragraph with your own summary of what your version does.

---

## How The System Works

This music recommender system uses content-based filtering to recommend songs by comparing their features to a user's preferences. Each song is evaluated using attributes such as genre, mood, tempo, energy, danceability, and acousticness. The recommender then gives songs a score based on how well these features match the user's taste. Genre and mood matches receive extra points, while numerical features are scored using a similarity calculation that rewards songs with values closest to the user's preferred settings. Once every song have been scored, the recommender ranks the songs from highest to lowest score and recommends the top matches. This weighted scoring system helps identify songs that best fit the user's overall music preferences isntead of relying on just one feature. Unlike other streaming services that consider the listening habits of millions of users through collaborative filtering, this system focuses only on matching song attributes a single user's preferences to generate personalized recommendations. 

Algorithm Recipe
- +2.0 points for matching genres
- +1.0 point for matching moods
- Similarity points for numerical features like energy, tempo, danceability, and acousticness based on how closely they match the user's preferences
- Add all points together to get final score
- Rank songs from highest to lowest score and recommend the top five matches

Expected Bias

Since the recommender gives more weight to genre and mood, it may recommend songs from those categories more often than songs with a similar vibe but different genre.

Features Used

Songs:

- Genre
- Mood
- Energy 
- Tempo
- Valence
- Danceability
- Acousticness

User Profile:

- Favorite genre
- Favorite mood
- Preferred energy level
- Preferred tempo

### Algorithm Recipe

For each song, the recommender builds up a score in the following order:

1. **Genre match** — the song gets a large bonus if its genre exactly matches the user's favorite genre, and no bonus otherwise. Genre is treated as the strongest signal of taste.
2. **Mood match** — the song gets a smaller bonus if its mood exactly matches the user's favorite mood.
3. **Energy closeness** — rather than requiring an exact match, the song earns partial credit based on how close its energy level is to the user's preferred energy. A perfect match earns full points, and the score fades the further apart they are.
4. **Danceability closeness** — the same "closer is better" logic is applied to danceability, but with a smaller weight than energy since it's a secondary preference.
5. **Acousticness closeness** — the same closeness logic is applied again, with the smallest weight, mostly acting as a tie-breaker between otherwise similar songs.
6. **Total and rank** — all the points from the steps above are added together into one overall score, along with a short explanation of what drove the match (e.g. genre matched, energy was close). Every song in the catalog is scored this way, then sorted from highest to lowest, and the top matches are returned as the recommendations.

In short: genre and mood act as strict yes/no bonuses because they are categories, while energy, danceability, and acousticness act as sliding-scale bonuses because they are measured on a continuum, and "close enough" should still count for something.

### Potential Biases

- **Over-prioritizing genre**: because genre carries the heaviest weight, this system might over-prioritize genre, ignoring great songs that match the user's mood or energy but happen to fall in a different genre bucket.
- **No credit for "close" categories**: genre and mood only earn points on an exact match, so closely related categories (like "pop" and "indie pop," or "happy" and "euphoric") are treated as total misses even though a person would consider them similar.
- **Dataset skew**: recommendations can only ever reflect the songs available in the catalog, so if certain genres or moods are over- or under-represented in the data, the recommendations will inherit that same imbalance.
- **Fixed profile assumptions**: the user profile is a single static snapshot of preferences, so the system has no way to account for a user's taste changing over time or varying by context (e.g. workout vs. relaxing).

---

## Getting Started

### Setup

1. Create a virtual environment (optional but recommended):

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Mac or Linux
   .venv\Scripts\activate         # Windows

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
python -m src.main
```

### Running Tests

Run the starter tests with:

```bash
pytest
```

You can add more tests in `tests/test_recommender.py`.

---

## Sample Recommendation Output

Paste a sample of your recommender's output here as a text block so a reader can see what it produces:

## Sample Recommendation Output

```text
============================================================
                   Top 5 Recommendations
============================================================
Profile: genre=pop, mood=happy, energy=0.8, tempo_bpm=120, danceability=0.65, acousticness=0.1
------------------------------------------------------------

1. Sunrise City - Neon Echo
   Score: 5.12
   Why:
     * genre match (+2.0)
     * mood match (+1.0)
     * energy closeness (+0.98)
     * danceability closeness (+0.43)
     * acousticness closeness (+0.23)
     * tempo closeness (+0.48)

2. Gym Hero - Max Pulse
   Score: 3.89
   Why:
     * genre match (+2.0)
     * energy closeness (+0.87)
     * acousticness closeness (+0.24)
     * tempo closeness (+0.40)

3. Rooftop Lights - Indigo Parade
   Score: 3.03
   Why:
     * mood match (+1.0)
     * energy closeness (+0.96)
     * danceability closeness (+0.42)
     * tempo closeness (+0.47)

4. Night Drive Loop - Neon Echo
   Score: 2.05
   Why:
     * energy closeness (+0.95)
     * danceability closeness (+0.46)
     * acousticness closeness (+0.22)
     * tempo closeness (+0.42)

5. Fiesta Nights - Rumba Del Sol
   Score: 1.91
   Why:
     * energy closeness (+0.95)
     * acousticness closeness (+0.24)

============================================================
```

**Screenshot or video** *(optional)*: <!-- Insert a screenshot or demo video link here -->

---

## Experiments You Tried

Use this section to document the experiments you ran. For example:

- What happened when you changed the weight on genre from 2.0 to 0.5
- What happened when you added tempo or valence to the score
- How did your system behave for different types of users

---

## Limitations and Risks

Summarize some limitations of your recommender.

Examples:

- It only works on a tiny catalog
- It does not understand lyrics or language
- It might over favor one genre or mood

You will go deeper on this in your model card.

---

## Reflection

Read and complete `model_card.md`:

[**Model Card**](model_card.md)

Write 1 to 2 paragraphs here about what you learned:

- about how recommenders turn data into predictions
- about where bias or unfairness could show up in systems like this



