"""
Data Exploration Notebook
Exploratory Data Analysis for TMDB Movie Dataset
"""

import pandas as pd
import numpy as np
import json
import matplotlib.pyplot as plt
import seaborn as sns

# Set style
sns.set_style("darkgrid")
plt.rcParams['figure.figsize'] = (12, 6)

def load_and_explore_data(movies_path, credits_path):
    """Load and explore the datasets"""
    
    print("=" * 80)
    print("TMDB MOVIE DATASET EXPLORATION")
    print("=" * 80)
    
    # Load datasets
    movies = pd.read_csv(movies_path)
    credits = pd.read_csv(credits_path)
    
    print("\n1. DATASET SHAPES")
    print(f"   Movies shape: {movies.shape}")
    print(f"   Credits shape: {credits.shape}")
    
    # Merge datasets
    movies = movies.merge(credits, on='title')
    print(f"   Merged shape: {movies.shape}")
    
    print("\n2. COLUMN INFORMATION")
    print(f"   Movies columns: {list(movies.columns)}")
    
    print("\n3. MISSING VALUES")
    missing = movies.isnull().sum()
    print(missing[missing > 0])
    
    print("\n4. DATA TYPES")
    print(movies.dtypes)
    
    print("\n5. BASIC STATISTICS")
    print(movies[['vote_average', 'popularity', 'revenue', 'budget']].describe())
    
    print("\n6. SAMPLE DATA")
    print(movies[['title', 'overview', 'genres', 'vote_average']].head())
    
    print("\n7. GENRE ANALYSIS")
    def extract_genres(genres_str):
        try:
            genres = json.loads(genres_str)
            return [g['name'] for g in genres]
        except:
            return []
    
    movies['genre_list'] = movies['genres'].apply(extract_genres)
    all_genres = []
    for genres in movies['genre_list']:
        all_genres.extend(genres)
    
    genre_counts = pd.Series(all_genres).value_counts()
    print(genre_counts)
    
    print("\n8. RELEASE DATE ANALYSIS")
    movies['release_date'] = pd.to_datetime(movies['release_date'], errors='coerce')
    movies['year'] = movies['release_date'].dt.year
    print(f"   Year range: {movies['year'].min()} - {movies['year'].max()}")
    print(f"   Movies per year (last 10 years):")
    print(movies['year'].value_counts().sort_index().tail(10))
    
    print("\n9. RATING DISTRIBUTION")
    print(f"   Average rating: {movies['vote_average'].mean():.2f}")
    print(f"   Median rating: {movies['vote_average'].median():.2f}")
    print(f"   Rating range: {movies['vote_average'].min()} - {movies['vote_average'].max()}")
    
    print("\n10. POPULARITY ANALYSIS")
    print(f"   Average popularity: {movies['popularity'].mean():.2f}")
    print(f"   Top 5 most popular movies:")
    print(movies.nlargest(5, 'popularity')[['title', 'popularity', 'vote_average']])
    
    return movies

def analyze_text_features(movies):
    """Analyze text features"""
    
    print("\n" + "=" * 80)
    print("TEXT FEATURES ANALYSIS")
    print("=" * 80)
    
    print("\n1. OVERVIEW STATISTICS")
    movies['overview_length'] = movies['overview'].fillna('').str.len()
    print(f"   Average overview length: {movies['overview_length'].mean():.0f} characters")
    print(f"   Max overview length: {movies['overview_length'].max()}")
    print(f"   Min overview length: {movies['overview_length'].min()}")
    
    print("\n2. KEYWORDS ANALYSIS")
    def count_keywords(keywords_str):
        try:
            keywords = json.loads(keywords_str)
            return len(keywords)
        except:
            return 0
    
    movies['keyword_count'] = movies['keywords'].apply(count_keywords)
    print(f"   Average keywords per movie: {movies['keyword_count'].mean():.2f}")
    print(f"   Max keywords: {movies['keyword_count'].max()}")
    
    print("\n3. CAST ANALYSIS")
    def count_cast(cast_str):
        try:
            cast = json.loads(cast_str)
            return len(cast)
        except:
            return 0
    
    movies['cast_count'] = movies['cast'].apply(count_cast)
    print(f"   Average cast members: {movies['cast_count'].mean():.2f}")
    print(f"   Max cast members: {movies['cast_count'].max()}")

if __name__ == '__main__':
    # Run exploration
    movies = load_and_explore_data(
        '../dataset/tmdb_5000_movies.csv',
        '../dataset/tmdb_5000_credits.csv'
    )
    
    analyze_text_features(movies)
    
    print("\n" + "=" * 80)
    print("EXPLORATION COMPLETE")
    print("=" * 80)
