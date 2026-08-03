# 🎵 VibeSync

## Context-Aware Music Recommendation System

---

## Project Summary

**VibeSync** is a context-aware music recommendation system that was improved upon the original recommender by introducing a retrieval step before scoring. Instead of evaluating every song, the system first retrieves songs that match the user's preferred genre or mood and then scores only those candidates. Recommendations are further personalized using the user's taste profile, recent listening history, and previously played song while reducing repeated recommendations through a cooldown mechanism. Logging, input validation, and automated testing improve the reliability of the system, making its behavior easier to understand and evaluate.

---

## Original Project

This project extends my **Module 3 Music Recommender Simulation**. The original project used a rule-based recommendation system to score songs from a local dataset based on a user's preferences, including genre, mood, energy, tempo, danceability, and acousticness. Every song was scored and ranked before returning the highest-scoring recommendations.

---

## How The System Works

VibeSync uses a retrieval-first, content-based recommendation approach to suggest songs based on a user's preferences. It begins by loading a local music dataset and retrieving songs that match the user's preferred genre or mood. If no matching songs are found, the system automatically falls back to searching the entire list of songs so recommendations are still be generated. The retrieved songs are then evaluated using attributes such as genre, mood, tempo, energy, danceability, and acousticness. The recommender assigns each candidate song a weighted score based on how closely these features match the user's preferences. Genre and mood matches receive the highest weights during scoring while numerical features are evaluated using similarity calculations that reward songs with values closest to a user's preferred settings. Unlike the original version, VibeSync also considers the user's recent listening history and the previously played song when ranking recommendations. This creates a more context-aware recommendation process in tune with the user and uses a cooldown mechanism to reduce repeated song suggestions. The highest-scoring songs are returned as the final recommendations, making the system both more efficient and more personalized than the original recommender.

## New AI Feature: Retrieval-Augmented Recommendation (RAG)

To improve the recommendation system, I added a retrieval step before scoring songs. Instead of scoring every song in the dataset, the system first retrieves songs that match the user's preferred genre or mood, improving efficiency. After retrieval, only the candidate songs are scored and ranked using the user's taste profile, recent listening history, previous song, and weighted song features such as energy, tempo, danceability, and acousticness. A cooldown mechanism also helps reduce repeated recommendations during a listening session. This aligns with the concept of Retrieval-Augmented Generation (RAG) because the system retrieves relevant information first before producing its final recommendations. By narrowing the search space before scoring, the recommendation process becomes more focused on the data given and efficient.

## Reliability and Logging

To improve the reliability of VibeSync, I added logging, validated inputs, automated testing, and fallback behavior throughout the recommendation process. The system logs important events during execution including: when the music dataset is loaded, how many songs are retrieved before scoring, when the system falls back to the entire list of songs because no other songs match the user's preferences, recommendation processing events, and any validation errors.

Input validation ensures that invalid or incomplete user preferences are handled without causing the application to fail. If retrieval does not find any matching songs, the system automatically falls back to searching the entire list of songs as a backup to maintain consistent recommendations. Reliability was also improved through automated testing using `pytest`. The tests verify that the retrieval filters songs correctly, scores behaves consistently, cooldown logic reduces repeated recommendations, listening history influences recommendations as expected, and fallback behavior works correctly when no matching songs are found. As a result, these features make the recommendation system more reliable and easier to debug across various user profiles.

## Architecture Overview

VibeSync is organized into separate components that each handle a specific part of the recommendation process. The retriever is responsible for narrowing the music catalog to songs that best match the user's preferences, while the recommendation engine evaluates those candidates using the system's scoring logic. Separating the retrieval section from scoring makes the recommendation process more modular and easier to maintain as new features continue being added.

Supporting components like input validation, logging, and automated testing help ensure the system is reliable and consistent. Input validation checks that user preferences are valid before recommendations are generated, logging records important events during execution, and automated tests verify that retrieval and scoring behave as expected. This design makes each component easier to develop, test, and improve independently without the failure of the entire system. The complete system architecture is shown in the file 'diagrams/architecture.mmd'.

## System Design

This recommender uses a content-based design built around two main data structures: song records and a user's taste profile.

Each song in `data/songs.csv` contains descriptive and numerical features used during retrieval and scoring such as the:

- title
- artist
- genre
- mood
- energy
- tempo in BPM
- valence
- danceability
- acousticness
- speechiness
- instrumentalness

The user taste profile also contains the preferences used to evaluate those songs like their:

- preferred genre
- preferred mood
- preferred energy
- preferred tempo
- preferred danceability
- preferred acousticness

The system first uses genre and mood as retrieval filters because they narrow down the user's list of preferred songs. It then applies weighted scoring to the retrieved candidates. Exact genre and mood matches receive fixed bonuses, while numerical features are scored based on how closely each song matches the user's preferred values.

The final score may also be adjusted using the user's recent listening history and their previously played song. These contextual signals help the recommender maintain continuity across a listening session instead of treating every recommendation as an independent decision. This design was chosen because it is transparent and easy to test based on a user's preferences. Every recommendation can be traced back to specific feature matches and scoring rules, making the system easier to evaluate.

## Setup Instructions

Follow the steps below to install and run VibeSync on your local machine.

### 1. Clone the Repository

```bash
git clone https://github.com/kruthipappula/applied-ai-system-project.git
cd applied-ai-system-project
cd applied-ai-system
```

### 2. (Optional) Create a Virtual Environment

Creating a virtual environment is recommended to keep project dependencies isolated.

**Windows**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python -m src.main
```

### 5. Run the Automated Tests

```bash
python -m pytest -q
```

Note: VibeSync uses the local music dataset located in `data/songs.csv`, so no external music APIs or services are required to run the recommendation system.

## Sample Interactions

### Example 1: High-Energy Pop Listener

**Input**

```text
Genre: Pop
Mood: Happy
Energy: 0.85
Tempo: 125
Danceability: 0.8
Acousticness: 0.05
```

**Output**

```text
Retrieved 3 candidate songs.

1. Sunrise City - Neon Echo
   Score: 5.12

   Why:
   - genre match (+2.0)
   - mood match (+1.0)
   - energy closeness (+0.97)
   - danceability closeness (+0.49)
   - acousticness closeness (+0.22)
   - tempo closeness (+0.44)
```

---

### Example 2: Chill Lofi Listener

**Input**

```text
Genre: Lofi
Mood: Chill
Energy: 0.3
Tempo: 70
Danceability: 0.45
Acousticness: 0.8
```

**Output**

```text
Retrieved 4 candidate songs.

1. Library Rain - Paper Lanterns
   Score: 5.10

   Why:
   - genre match (+2.0)
   - mood match (+1.0)
   - energy closeness (+0.95)
   - danceability closeness (+0.44)
   - acousticness closeness (+0.24)
   - tempo closeness (+0.48)
```

---

### Example 3: Unknown Genre and Mood (Fallback Retrieval)

**Input**

```text
Genre: k-pop
Mood: hyped
Energy: 0.7
Tempo: 128
```

**Output**

```text
No songs matched the requested genre or mood.

The system automatically fell back to the full catalog and generated recommendations.

1. Rooftop Lights - Indigo Parade
   Score: 1.41

   Why:
   - energy closeness (+0.94)
   - tempo closeness (+0.47)
```

## Design Decisions

One of the most significant design decisions was putting the retrieval step before scoring songs. In the original project, every song in the dataset was evaluated for every recommendation request, regardless of how well it matched the user's preferences. By retrieving candidate songs based on the user's preferred genre or mood first, the recommendation engine only needs to score a smaller, more relevant set of songs. This makes the recommendation process more efficient while keeping recommendations focused on the user's interests.

Another design decision was incorporating recent listening history and the previously played song into the scoring process. Rather than treating every recommendation independently, these contextual features allow the system to generate recommendations that feel more like a continuous listening session. A cooldown mechanism was also added to reduce immediate repetition and increase variety across recommendations.

Finally, I chose to keep the recommendation system more rule based instead of replacing it with a machine learning model. A rule based system is easier to understand, explain, and test because every recommendation can be traced back to specific feature matches and scoring rules.

### Trade-offs

Introducing retrieval before scoring improves efficiency, but it may exclude songs that could have been good matches based on numerical features alone. This means some songs may be filtered out before the recommendation system has a chance to compare all their features to the user's preferences. To reduce this limitation, the system automatically falls back to searching the entire catalog whenever no songs match the user's preferred genre or mood. Similarly, using a rule based recommendation system provides transparency and predictable behavior, but it cannot learn from user feedback or adapt over time the way other recommendation systems can. 


## Testing Summary

VibeSync was evaluated using both automated testing with `pytest` and manual testing with multiple user preference profiles to verify that the recommendation workflow behaved as expected.

The automated tests confirmed that:

- songs are retrieved correctly based on genre or mood
- the recommendation system scores and ranks songs consistently
- the fallback to the full list of songs works when no matching songs are retrieved
- recent listening history and the previously played song influence recommendations as intended
- the cooldown mechanism reduces immediate repetition
- input validation safely handles invalid or incomplete user preferences

During manual testing, the recommendation system produced relevant recommendations for a variety of user profiles, and the retrieval-first workflow consistently reduced the number of songs that needed to be scored.

One challenge encountered during testing was balancing retrieval with recommendation quality. Filtering the list of songs too aggressively could exclude songs that were still strong matches based on their numerical features. Adding a fallback to the full list of songs helped address this issue while keeping recommendations reliable.

Overall, all automated tests passed successfully. Through testing, I learned that retrieval can improve efficiency, but reliable recommendation systems also need validation, fallback behavior, and thorough testing to produce consistent and useful results.

### Evaluation Results

| Evaluation | Result |
|------------|--------|
| Automated Tests | 34 tests passed successfully |
| Retrieval Filtering | Successfully retrieved songs matching genre or mood |
| Recommendation Ranking | Produced consistent rankings across multiple user profiles |
| Fallback Behavior | Successfully returned recommendations when no genre or mood matches were found |
| Logging & Validation | Logged retrieval, fallback, and validation events without application failures |


## Reflection

For a more in depth Responsible AI reflection, see **[model_card.md](model_card.md)**.

Building VibeSync helped me better understand how recommendation systems combine retrieval, scoring, and contextual information to generate personalized results. By expanding on my original project, I learned that improving an AI system is not just about making better recommendations but also has to do with making sure the system is more reliable, efficient, and easier to understand through features like retrieval, logging, validation, and automated testing.

This project also reinforced the importance of design decisions and trade-offs. While retrieval before scoring improves efficiency and minimizes the number of recommendations made, it also highlights the need for fallback behavior to avoid excluding potentially relevant songs. Overall, building VibeSync gave me a better understanding of how real-world AI systems should be able to balance performance, reliability, and transparency while solving practical problems.

---
