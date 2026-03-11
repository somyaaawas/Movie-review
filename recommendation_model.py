"""
Netflix Movie Recommendation System - Model Training Module
Handles data loading, preprocessing, and model training
"""

import pandas as pd
import numpy as np
import pickle
import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import warnings
warnings.filterwarnings('ignore')


class MovieRecommendationModel:
    """Content-based movie recommendation system using TF-IDF and Cosine Similarity"""
    
    def __init__(self):
        self.movies = None
        self.similarity_matrix = None
        self.movie_index = None
        
    def load_data(self, movies_path, credits_path):
        """Load and merge TMDB datasets"""
        print("Loading datasets...")
        movies = pd.read_csv(movies_path)
        credits = pd.read_csv(credits_path)
        
        # Merge datasets
        movies = movies.merge(credits, on='title')
        print(f"Loaded {len(movies)} movies")
        return movies
    
    def preprocess_data(self, movies):
        """Clean and preprocess movie data"""
        print("Preprocessing data...")
        
        # Handle missing values
        movies['overview'] = movies['overview'].fillna('')
        movies['genres'] = movies['genres'].fillna('[]')
        movies['keywords'] = movies['keywords'].fillna('[]')
        movies['cast'] = movies['cast'].fillna('[]')
        movies['crew'] = movies['crew'].fillna('[]')
        
        # Select relevant columns (poster_path may not exist in all datasets)
        cols_to_select = ['id', 'title', 'overview', 'genres', 'keywords', 
                         'cast', 'crew', 'vote_average', 'release_date', 'popularity']
        
        # Add poster_path if it exists
        if 'poster_path' in movies.columns:
            cols_to_select.append('poster_path')
        else:
            movies['poster_path'] = None
            cols_to_select.append('poster_path')
        
        movies = movies[cols_to_select]
        
        # Remove duplicates
        movies = movies.drop_duplicates(subset=['title'])
        
        # Reset index
        movies = movies.reset_index(drop=True)
        
        print(f"Preprocessed {len(movies)} movies")
        return movies
    
    def extract_features(self, json_str, num_items=3):
        """Extract top features from JSON string"""
        try:
            data = json.loads(json_str)
            if isinstance(data, list):
                return ' '.join([item.get('name', '') for item in data[:num_items]])
        except:
            pass
        return ''
    
    def extract_director(self, crew_str):
        """Extract director from crew JSON"""
        try:
            crew = json.loads(crew_str)
            for member in crew:
                if member.get('job') == 'Director':
                    return member.get('name', '')
        except:
            pass
        return ''
    
    def feature_engineering(self, movies):
        """Create feature matrix from movie attributes"""
        print("Engineering features...")
        
        # Extract genres
        movies['genres'] = movies['genres'].apply(
            lambda x: self.extract_features(x, num_items=3)
        )
        
        # Extract keywords
        movies['keywords'] = movies['keywords'].apply(
            lambda x: self.extract_features(x, num_items=5)
        )
        
        # Extract cast
        movies['cast'] = movies['cast'].apply(
            lambda x: self.extract_features(x, num_items=3)
        )
        
        # Extract director
        movies['director'] = movies['crew'].apply(self.extract_director)
        
        # Combine all features
        movies['combined_features'] = (
            movies['overview'] + ' ' +
            movies['genres'] + ' ' +
            movies['keywords'] + ' ' +
            movies['cast'] + ' ' +
            movies['director']
        )
        
        # Clean text
        movies['combined_features'] = movies['combined_features'].str.lower()
        
        return movies
    
    def build_similarity_matrix(self, movies):
        """Build cosine similarity matrix using TF-IDF"""
        print("Building similarity matrix...")
        
        # TF-IDF Vectorization
        tfidf = TfidfVectorizer(
            max_features=5000,
            stop_words='english',
            ngram_range=(1, 2)
        )
        
        tfidf_matrix = tfidf.fit_transform(movies['combined_features'])
        
        # Compute cosine similarity
        similarity_matrix = cosine_similarity(tfidf_matrix)
        
        print(f"Similarity matrix shape: {similarity_matrix.shape}")
        return similarity_matrix
    
    def train(self, movies_path, credits_path):
        """Train the recommendation model"""
        # Load data
        self.movies = self.load_data(movies_path, credits_path)
        
        # Preprocess
        self.movies = self.preprocess_data(self.movies)
        
        # Feature engineering
        self.movies = self.feature_engineering(self.movies)
        
        # Build similarity matrix
        self.similarity_matrix = self.build_similarity_matrix(self.movies)
        
        # Create movie index mapping
        self.movie_index = pd.Series(
            self.movies.index,
            index=self.movies['title']
        ).drop_duplicates()
        
        print("Model training completed!")
        return self
    
    def get_recommendations(self, movie_title, num_recommendations=10):
        """Get movie recommendations based on similarity"""
        if movie_title not in self.movie_index.index:
            return []
        
        # Get movie index
        movie_idx = self.movie_index[movie_title]
        
        # Get similarity scores
        sim_scores = list(enumerate(self.similarity_matrix[movie_idx]))
        
        # Sort by similarity score
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
        
        # Get top recommendations (excluding the movie itself)
        sim_scores = sim_scores[1:num_recommendations + 1]
        
        # Get movie indices
        movie_indices = [i[0] for i in sim_scores]
        
        # Return recommended movies with scores
        recommendations = []
        for idx in movie_indices:
            movie_data = self.movies.iloc[idx]
            recommendations.append({
                'title': movie_data['title'],
                'similarity_score': self.similarity_matrix[movie_idx][idx],
                'poster_path': movie_data['poster_path'],
                'vote_average': movie_data['vote_average'],
                'overview': movie_data['overview'][:100] + '...' if len(movie_data['overview']) > 100 else movie_data['overview']
            })
        
        return recommendations
    
    def get_trending_movies(self, num_movies=10):
        """Get trending movies based on popularity and rating"""
        trending = self.movies.nlargest(num_movies, 'popularity')[
            ['title', 'poster_path', 'vote_average', 'popularity', 'overview']
        ]
        
        return trending.to_dict('records')
    
    def get_movies_by_genre(self, genre, num_movies=10):
        """Get movies filtered by genre"""
        filtered = self.movies[self.movies['genres'].str.contains(genre, case=False, na=False)]
        movies_list = filtered.nlargest(num_movies, 'popularity')[
            ['title', 'poster_path', 'vote_average', 'popularity']
        ]
        
        return movies_list.to_dict('records')
    
    def save_model(self, movies_pkl_path, similarity_pkl_path):
        """Save trained model to pickle files"""
        print("Saving model...")
        
        # Save movies dataframe
        with open(movies_pkl_path, 'wb') as f:
            pickle.dump(self.movies, f)
        
        # Save similarity matrix
        with open(similarity_pkl_path, 'wb') as f:
            pickle.dump(self.similarity_matrix, f)
        
        print(f"Model saved to {movies_pkl_path} and {similarity_pkl_path}")
    
    def load_model(self, movies_pkl_path, similarity_pkl_path):
        """Load trained model from pickle files"""
        print("Loading model...")
        
        with open(movies_pkl_path, 'rb') as f:
            self.movies = pickle.load(f)
        
        with open(similarity_pkl_path, 'rb') as f:
            self.similarity_matrix = pickle.load(f)
        
        # Recreate movie index
        self.movie_index = pd.Series(
            self.movies.index,
            index=self.movies['title']
        ).drop_duplicates()
        
        print("Model loaded successfully!")
        return self


def train_and_save_model(movies_path, credits_path, output_dir='./'):
    """Convenience function to train and save model"""
    model = MovieRecommendationModel()
    model.train(movies_path, credits_path)
    model.save_model(
        f'{output_dir}/movies.pkl',
        f'{output_dir}/similarity.pkl'
    )
    return model


if __name__ == '__main__':
    # Example usage
    model = train_and_save_model(
        'dataset/tmdb_5000_movies.csv',
        'dataset/tmdb_5000_credits.csv'
    )
    
    # Test recommendations
    recommendations = model.get_recommendations('The Dark Knight', num_recommendations=10)
    print("\nRecommendations for 'The Dark Knight':")
    for i, movie in enumerate(recommendations, 1):
        print(f"{i}. {movie['title']} (Score: {movie['similarity_score']:.4f})")
