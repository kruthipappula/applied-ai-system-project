# 🎧 Model Card: Music Recommender Simulation

## 1. Model Name  

VibeFinder 1.0

---

## 2. Intended Use  

This recommender suggests songs based on a user's preferences such as genre, mood, and energy level. It uses a content-based filtering approach, meaning it compares a user's preferences to the features of each song and recommends the songs with the highest scores. This project was created for classroom learning to demonstrate how a basic recommendation system works. It is inteded to show how song features and user preferences can be combined to generate personalized recommendations in a simple way.

---

## 3. How the Model Works  

This recommender system uses a content-based filtering approach, which means it recommends songs by comparing their features to a user's preferences. Each song includes features such as genre, mood, energy level, tempo, danceability, and acousticness. The user provides their preferred genre, mood, energy level, and other preferences which are compared to every song in the dataset. The recommender then gives each song a score based on how well it matches the user's preferences. Songs receive bonus points when the genre or mood matches, while numerical features like energy, tempo, etc. earn similar points based on how close they are to the user's preferred values. After every song has been scored, the songs are ranked from highest to lowest and the top matches are recommended. Compared to the starter project, I expanded on the scoring system that was set in place by adding features such as tempo, danceability, and acousticness. I also added explanations for each recommendation so users can see why a song received the score that it did. 

---

## 4. Data  

The recommender uses a dataset of **17 songs** stored in `songs.csv`. Each song includes some features like genre, mood, energy, tempo, etc. The dataset contains a variety of genres from pop, lofi, rock, to jazz, indie pop, metal, classical, etc. I also expanded the original starter dataset by adding more songs to increase the variety of genres and moods available for recommendations. Even with these additions, though, the dataset is still relatively small and cannot represent every type of music or listener's preferences. Therefore, some recommendations are limited to the songs available in the dataset.

---

## 5. Strengths  

The recommender works well for users with clear music preferences, such as the High-Energy Pop, Chill Lofi, and Deep Intense Rock profiles that I tested. The recommendations generally matched what I expected because songs with similar genres, moods, and energy levels consistently ranked near the top. I also found that combining genre and mood with numerical features like energy, tempo, danceability, and acousticness helped produce recommendations that felt more personalized. Including explanations for each recommendation made it easy to understand why a song received its score, making the system more transparent and easier to evaluate.

---

## 6. Limitations and Bias 

One weakness I discovered during my experiment was that changing the feature weights had a noticeable impact on the recommendations. After increasing the importance of energy and reducing the importance of genre, songs with energy levels closer to the user's preference moved higher in the rankings, even when they did not match the preferred genre. This showed that the recommender can over-prioritize whichever feature has the highest weight. As a result, some songs that better match the user's overall taste may rank lower than expected.

---

## 7. Evaluation

I tested the recommender using four different user profiles to see how well it adapted to different musical preferences. The profiles included High-Energy Pop, Chill Lofi, Deep Intense Rock, and a Conflicting Energy vs. Mood profile to test an edge case. The recommendations changed in ways that made sense for each profile. The High-Energy Pop profile recommended upbeat pop songs with high energy, while the Chill Lofi profile recommended slower, more relaxing song that matched the user's lower energy preference. The Deep Intense Rock profile shifted the recommendations toward heavier rock songs with higher energy, showing that the recommender responded to different genres and moods. The Conflicting Energy vs. Mood profile produced the most surprising results. Even though the user preferred a peaceful mood, songs with high energy and a matching genre still ranked near the top. This showed that the genre and energy weights had a stronger influence on the final recommendations than mood. One song that appeared in multiple recommendation lists was *Gym Hero*. It ranked highly because its high energy level closely matched several user profiles, even when the genre or mood was not a perfect match. This demonstrated how strong matches in one feature can sometimes outweigh weaker matches in others. 

### High-Energy Pop

```text
============================================================
          [High-Energy Pop] Top 5 Recommendations           
============================================================
Profile: genre=pop, mood=happy, energy=0.85, tempo_bpm=125, danceability=0.8, acousticness=0.05
------------------------------------------------------------

1. Sunrise City - Neon Echo
   Score: 5.12
   Why:
     * genre match (+2.0)
     * mood match (+1.0)
     * energy closeness (+0.97)
     * danceability closeness (+0.49)
     * acousticness closeness (+0.22)
     * tempo closeness (+0.44)

2. Gym Hero - Max Pulse
   Score: 4.07
   Why:
     * genre match (+2.0)
     * energy closeness (+0.92)
     * danceability closeness (+0.46)
     * acousticness closeness (+0.25)
     * tempo closeness (+0.44)

3. Rooftop Lights - Indigo Parade
   Score: 3.07
   Why:
     * mood match (+1.0)
     * energy closeness (+0.91)
     * danceability closeness (+0.49)
     * tempo closeness (+0.49)

4. Skyfall Euphoria - Pulse Horizon
   Score: 2.08
   Why:
     * energy closeness (+0.90)
     * danceability closeness (+0.47)
     * acousticness closeness (+0.24)
     * tempo closeness (+0.47)

5. Fiesta Nights - Rumba Del Sol
   Score: 1.98
   Why:
     * energy closeness (+1.00)
     * danceability closeness (+0.45)
     * acousticness closeness (+0.23)

============================================================
```

### Chill Lofi

```text
============================================================
             [Chill Lofi] Top 5 Recommendations             
============================================================
Profile: genre=lofi, mood=chill, energy=0.3, tempo_bpm=70, danceability=0.45, acousticness=0.8
------------------------------------------------------------

1. Library Rain - Paper Lanterns
   Score: 5.10
   Why:
     * genre match (+2.0)
     * mood match (+1.0)
     * energy closeness (+0.95)
     * danceability closeness (+0.44)
     * acousticness closeness (+0.24)
     * tempo closeness (+0.48)

2. Midnight Coding - LoRoom
   Score: 4.96
   Why:
     * genre match (+2.0)
     * mood match (+1.0)
     * energy closeness (+0.88)
     * danceability closeness (+0.42)
     * acousticness closeness (+0.23)
     * tempo closeness (+0.43)

3. Focus Flow - LoRoom
   Score: 3.99
   Why:
     * genre match (+2.0)
     * energy closeness (+0.90)
     * danceability closeness (+0.43)
     * acousticness closeness (+0.24)
     * tempo closeness (+0.42)

4. Spacewalk Thoughts - Orbit Bloom
   Score: 3.10
   Why:
     * mood match (+1.0)
     * energy closeness (+0.98)
     * danceability closeness (+0.48)
     * acousticness closeness (+0.22)
     * tempo closeness (+0.42)

5. Grandpa's Porch - Willow Creek Ramblers
   Score: 2.01
   Why:
     * energy closeness (+1.00)
     * danceability closeness (+0.48)
     * acousticness closeness (+0.25)

============================================================
```

### Deep Intense Rock

```text
============================================================
         [Deep Intense Rock] Top 5 Recommendations          
============================================================
Profile: genre=rock, mood=intense, energy=0.9, tempo_bpm=150, danceability=0.45, acousticness=0.08
------------------------------------------------------------

1. Storm Runner - Voltline
   Score: 5.11
   Why:
     * genre match (+2.0)
     * mood match (+1.0)
     * energy closeness (+0.99)
     * acousticness closeness (+0.24)
     * tempo closeness (+0.48)

2. Gym Hero - Max Pulse
   Score: 2.85
   Why:
     * mood match (+1.0)
     * energy closeness (+0.97)
     * acousticness closeness (+0.24)

3. Iron Maiden Rage - Voltline
   Score: 2.02
   Why:
     * energy closeness (+0.93)
     * danceability closeness (+0.50)
     * acousticness closeness (+0.23)

4. Skyfall Euphoria - Pulse Horizon
   Score: 1.79
   Why:
     * energy closeness (+0.95)
     * acousticness closeness (+0.24)

5. Sunrise City - Neon Echo
   Score: 1.71
   Why:
     * energy closeness (+0.92)
     * acousticness closeness (+0.23)

============================================================
```

### Conflicting Energy vs. Mood

```text
============================================================
    [Conflicting Energy vs. Mood] Top 5 Recommendations     
============================================================
Profile: genre=metal, mood=peaceful, energy=0.95, tempo_bpm=160, danceability=0.5, acousticness=0.1
------------------------------------------------------------

1. Iron Maiden Rage - Voltline
   Score: 4.12
   Why:
     * genre match (+2.0)
     * energy closeness (+0.98)
     * danceability closeness (+0.47)
     * acousticness closeness (+0.23)
     * tempo closeness (+0.43)

2. Storm Runner - Voltline
   Score: 2.06
   Why:
     * energy closeness (+0.96)
     * danceability closeness (+0.42)
     * acousticness closeness (+0.25)
     * tempo closeness (+0.43)

3. Gym Hero - Max Pulse
   Score: 1.79
   Why:
     * energy closeness (+0.98)
     * acousticness closeness (+0.24)

4. Skyfall Euphoria - Pulse Horizon
   Score: 1.78
   Why:
     * energy closeness (+1.00)
     * acousticness closeness (+0.23)

5. Moonlit Sonata Reprise - Aria Solstice
   Score: 1.65
   Why:
     * mood match (+1.0)

============================================================
```

The recommendations changed appropriately for each profile. The High-Energy Pop profile recommended energetic pop songs, while the Chill Lofi profile recommended slower and more relaxing tracks. The Deep Intense Rock profile consistently ranked rock songs with high energy near the top.

The Conflicting Energy vs. Mood profile produced the most interesting results because the recommender favored genre and energy over mood. This showed that the weighting of different features can have a significant impact on the final recommendations.

---

## 8. Future Work  
 
If I continued working on this recommender, I would first expand the dataset by adding more songs, genres, and moods so the recommendations would be more diverse. I would also experiment with adjusting the scoring weights to better balance genre, mood, and numerical features like energy and tempo. Another improvement could be to include additional information, such as favorite artists, lyrics, or user listening history, to create more personalized recommendations. Finally, I would improve the explanation feature so users could better understand why each song was recommended.

---

## 9. Personal Reflection  

The biggest thing I learned from this project was how recommendation systems can turn user preferences into personalized suggestions. Before building, I did not realize how much the feature weights could impact the final rankings. Even small adjustments, like increasing the importance of energy, noticeably changed the recommendations. AI tools such as Claude helped me brainstorm scoring ideas, debug my code, and improve the overall structure of my recommender which would otherwise have taken more time. At the same time, it was still important that I carefully review the suggestions and compare them to the project requirements to make sure the logic was correct. It was surprising that a relatively simple weighted scoring system could still produce recommendations that felt realistic. If I continued to improve this project, I would add a larger dataset and further explore combining content-based filtering with user listening history to make recommendations. 
