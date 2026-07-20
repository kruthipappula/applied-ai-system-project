# 🎵 Music Recommender Simulation

## Project Summary

In this project you will build and explain a small music recommender system.

Your goal is to:

- Represent songs and a user "taste profile" as data
- Design a scoring rule that turns that data into recommendations
- Evaluate what your system gets right and wrong
- Reflect on how this mirrors real world AI recommenders

This project simulates a simple content-based music recommender. It compares a user's music preferences to song features like genre, mood, enregy, etc. and then assigns each song a weighted score. The highest scoring songs are recommended, allowing users to see how different features influence final recommendations. 

---

## How The System Works

This music recommender system uses content-based filtering to recommend songs by comparing their features to a user's preferences. Each song is evaluated using attributes such as genre, mood, tempo, energy, danceability, and acousticness. The recommender then gives songs a score based on how well these features match the user's taste. Genre and mood matches receive extra points, while numerical features are scored using a similarity calculation that rewards songs with values closest to the user's preferred settings. Once every song has seen scored, the recommender ranks the songs from highest to lowest score and recommends the top matches. This weighted scoring system helps identify songs that best fit the user's overall music preferences instead of relying on just one feature. Unlike other streaming services that consider the listening habits of millions of users through collaborative filtering, this system focuses only on matching song attributes to a single user's preferences to generate personalized recommendations. 

Features Used

Songs:

- genre
- mood
- energy
- tempo_bpm
- valence
- danceability
- acousticness

User Profile:

- preferred_genre
- preferred_mood
- preferred_energy
- preferred_tempo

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
python -m pytest
```

You can add more tests in `tests/test_recommender.py`.

---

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
![alt text](image-1.png)

---

## Experiments You Tried

### Accuracy

The recommendations matched the expected preferences for each user profile. For example, the Chill Lofi profile ranked songs like *Library Rain* and *Midnight Coding* highly because they closely matched the preferred genre, mood, and other song features.

### Why a Song Ranked First

For the Chill Lofi profile, *Library Rain* ranked first because it matched both teh preferred genre and mood while also having energy, tempo, danceability, and acousticness values that were very close to the user's preferences. These combined similarities gave it the highest overall score.


### Surprises

One interesting result was that some songs still ranked highly even without matching the preferred genre. This happened because their numerical features, such as energy, tempo, and danceability, were very similar to the user's preferences, showing that similarity scoring can sometimes compensat for an exact genre mismatch.


### Experiment: Changing Feature Weights

I experimented by increasing the weight of the energy feature while reducing the weight of genre. After making this change, songs with energy levels closer to the user's preferred value ranked higher, even when they belonged to a different genre. This demonstrated how changing feature weights can signficantly influence the recommendations and highlighted the importance of carefully balancing the scoring system.

---

## Limitations and Risks

This recommender has several limitations. It relies on a relatively small dataset, so it cannot represent every type of music or every listener's preferences. It also only considers a limited set of song features, such as genre, mood, energy, tempo, danceability, and acoustiness. The system does not understand lyrics, artists, listening history, or the context in which someone wants to listen to music. Because the recommender uses fixed feature weights, it may favor certain song characteristics more than others. For example, giving more weight to genre or energy can cause songs with those matching features to rank higher, even if another song might better fit the user's overall taste. These limitations make the system much simpler than real-world recommendation systems.

---

## Reflection

Read and complete `model_card.md`:

[**Model Card**](model_card.md)

Building this project helped me understand how recommender systems turn user preferences into numerical scores that can be used to rank and recommend items. Even with a simple weighted scoring system, I was able to generate recommendations that generally matched different user profiles. I also learned that changing feature weights can noticeably affect the recommendations, showing how important these design choices are. This project also showed me how bias can appear in recommendation systems. A small dataset and fixed scoring rules can limit the variety of recommendations and favor certain genres or features over others. Real-world systems need much larger datasets, more advanced algorithms, and continuous evaluation to provide recommendations that are both accurate and fair.



