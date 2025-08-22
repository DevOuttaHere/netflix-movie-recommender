import pandas as pd
import numpy as np
from difflib import get_close_matches

# Load and clean dataset
df = pd.read_csv("data/netflix_titles.csv")
df.dropna(subset=['cast', 'listed_in'], inplace=True)

# Add fake IMDb ratings (or replace with real ones)
np.random.seed(42)
df['imdb_rating'] = np.random.uniform(5.0, 9.0, size=len(df)).round(1)

# Helper to get best match title
def find_best_title(user_input):
    all_titles = df['title'].dropna().unique().tolist()
    matches = get_close_matches(user_input, all_titles, n=1, cutoff=0.6)
    return matches[0] if matches else None

# Main recommender
def get_recommendations(user_input):
    matched_title = find_best_title(user_input)
    if not matched_title:
        return [], []

    movie_row = df[df['title'] == matched_title].iloc[0]

    genres = [g.strip() for g in movie_row['listed_in'].split(',')]
    actors = [a.strip() for a in movie_row['cast'].split(',')]

    # Genre-based recommendations
    genre_matches = df[df['listed_in'].apply(lambda x: any(g in x for g in genres))]
    genre_matches = genre_matches[df['title'] != matched_title]
    genre_matches = genre_matches[['title', 'imdb_rating']].drop_duplicates()
    genre_matches = genre_matches.sort_values(by='imdb_rating', ascending=False)
    genre_recs = genre_matches.head(10).values.tolist()

    # Actor-based recommendations (only lead actor)
    actor_matches = df[df['cast'].apply(lambda x: any(actor in x for actor in actors[:1]))]
    actor_matches = actor_matches[df['title'] != matched_title]
    actor_matches = actor_matches[['title', 'imdb_rating']].drop_duplicates()
    actor_matches = actor_matches.sort_values(by='imdb_rating', ascending=False)
    actor_recs = actor_matches.head(10).values.tolist()

    return genre_recs, actor_recs
