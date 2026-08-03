# 🎧 Model Card: VibeSync

## 1. Model Name

**VibeSync**

---

## 2. Intended Use

VibeSync is a context-aware music recommender that suggests songs from a local dataset based on the user's preferences, recent listening history, and previously played song. It was built to demonstrate a retrieval-first recommendation workflow using Retrieval-Augmented Generation (RAG), where relevant songs are retrieved before scored and ranked. The project also demonstrates how logging, validation, and automated testing can improve the reliability and transparency of an AI-powered recommendation system.

---

## 3. How the Model Works

The system first retrieves songs that matches the user's preferred genre or mood before scoring them using weighted song features, recent listening history, and the previously played song. The scoring process compares attributes such as energy, tempo, danceability, and acousticness to the user's preferences to rank the retrieved candidates. A cooldown mechanism also helps reduce repeated recommendations, and the highest-ranked songs are returned as the final recommendations.

---

## 4. Data

The model uses a local dataset (`songs.csv`) containing songs with features such as genre, mood, artist, energy, tempo, danceability, acousticness, speechiness, and instrumentalness. These features are used to during both the retrieval and scoring stages to generate personalized recommendations. While the dataset includes a variety of genres and moods, it is meant to be small and only represent the songs available in the local list of songs.

---

## 5. Strengths

- Retrieval focuses recommendations on relevant songs based on the user's preferences
- Listening history, previous song context, and cooldown logic make recommendations feel more natural and reduce repetition
- Logging, validation, fallback behavior, and automated tests make the system easier to understand, debug, and reproduce

---

## 6. Limitations and Biases

The recommender can only recommend songs that exist in the local dataset. It also places the greater emphasis on genre and mood, so songs with different labels but similar characteristics may rank lower. Additionally, since the system retrieves songs before scoring them, some potentially relevant songs may be filtered out before all their features are evaluated. Since the recommender is rule based, it also cannot learn from user feedback or adapt its recommendations over time.

---

## 7. Evaluation

The system was tested using automated `pytest` tests and multiple user profiles.

Results:

- 34 automated tests passed.
- Retrieval, ranking, fallback behavior, cooldown, and input validation all performed as expected.
- Recommendations remained consistent across different listening profiles.

---

## 8. Future Work

Future improvements could include expanding the dataset, supporting greater user feedback, adding more song features and specifications, and exploring collaborative filtering like Spotify and YouTube Music do.

---

## 9. Personal Reflection

Building VibeSync changed the way I think about AI systems. At first, I thought a good recommender was mostly about matching a user's preferences and creating an effective scoring algorithm. As I continued working on the project, I realized that recommendation systems involve much more than simply ranking songs. Retrieval, testing, validation, and reliability are just as important as the recommendation algorithm itself. One thing that surprised me during testing was how much the retrieval step changed the recommendation process. While it made recommendations more focused and efficient, it also showed me why fallback behavior was important when no matching songs were retrieved. This project taught me that building a successful AI system isn't only about producing good results but also about making sure the system is reliable, easy to understand, and able to handle various situations without breaking. 

### AI Collaboration

Claude, ChatGPT, and GitHub Copilot were helpful throughout the project for brainstorming ideas, debugging code, and improving overall organization of the project. One of the most helpful suggestions was introducing a retrieval first workflow which helped make the recomendation process more efficient and aligned the project with the Retrieval-Augmented Recommendation (RAG) requirement. One suggestion that was less helpful was integrating external music APIs such as Spotify. While it seemed like an interesting idea to use external data that is widely used, it added unncessary complexity and shifted the focus away from the project's main goal. After reviewing the requirements, I decided to keep the recommender more focused on the local dataset. This made the system easier to understand, test, and be more reliable while demonstratingthe required AI concepts.

### Ethical Considerations

VibeSync was built as a class project so it isn't meant to replace a real music recommendation platform. Since it relies on a small local dataset and fixed scoring rules, its recommendations are limited to the songs available and may not reflect every user's taste. Someone could misunderstand VibeSync by assuming its recommendations are completely objective or representative of all music. In actuality, recommendations are limited by the local dataset and the scoring rules used by the system. To prevent this, I documented how the recommendation system works as well as its limitations so users can understand how recommendations are generated and where the system may lack in ability. 
