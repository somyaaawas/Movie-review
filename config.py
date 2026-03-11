"""
Configuration Module
Centralized configuration for the Netflix Recommendation System
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# TMDB API Configuration
TMDB_API_KEY = os.getenv('TMDB_API_KEY', '')
TMDB_IMAGE_BASE_URL = 'https://image.tmdb.org/t/p/w500'
TMDB_REQUEST_TIMEOUT = 5  # seconds

# Model Configuration
MODEL_CONFIG = {
    'max_features': 5000,
    'stop_words': 'english',
    'ngram_range': (1, 2),
    'num_recommendations': 10,
    'num_trending': 15,
}

# File Paths
DATA_PATHS = {
    'movies_csv': 'dataset/tmdb_5000_movies.csv',
    'credits_csv': 'dataset/tmdb_5000_credits.csv',
    'movies_pkl': 'movies.pkl',
    'similarity_pkl': 'similarity.pkl',
}

# Streamlit Configuration
STREAMLIT_CONFIG = {
    'page_title': 'Netflix Recommendation System',
    'page_icon': '🎬',
    'layout': 'wide',
    'initial_sidebar_state': 'expanded',
}

# UI Configuration
UI_CONFIG = {
    'primary_color': '#e50914',  # Netflix red
    'background_color': '#141414',  # Netflix dark
    'secondary_background_color': '#2f2f2f',
    'text_color': '#ffffff',
    'accent_color': '#ffd700',  # Gold for ratings
}

# Genres for filtering
GENRES = [
    'Action',
    'Adventure',
    'Animation',
    'Comedy',
    'Crime',
    'Documentary',
    'Drama',
    'Family',
    'Fantasy',
    'History',
    'Horror',
    'Music',
    'Mystery',
    'Romance',
    'Science Fiction',
    'Thriller',
    'War',
    'Western',
]

# Feature extraction configuration
FEATURE_CONFIG = {
    'genres_count': 3,
    'keywords_count': 5,
    'cast_count': 3,
}

# Recommendation parameters
RECOMMENDATION_CONFIG = {
    'min_recommendations': 5,
    'max_recommendations': 20,
    'default_recommendations': 10,
}

# Cache configuration
CACHE_CONFIG = {
    'ttl': 3600,  # 1 hour
    'max_size': 100,
}

# Logging configuration
LOGGING_CONFIG = {
    'level': 'INFO',
    'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
}

# Performance thresholds
PERFORMANCE_CONFIG = {
    'max_recommendation_time': 1.0,  # seconds
    'max_api_request_time': 5.0,  # seconds
}

def get_config(section):
    """Get configuration section"""
    config_map = {
        'tmdb': TMDB_API_KEY,
        'model': MODEL_CONFIG,
        'data': DATA_PATHS,
        'streamlit': STREAMLIT_CONFIG,
        'ui': UI_CONFIG,
        'genres': GENRES,
        'features': FEATURE_CONFIG,
        'recommendations': RECOMMENDATION_CONFIG,
        'cache': CACHE_CONFIG,
        'logging': LOGGING_CONFIG,
        'performance': PERFORMANCE_CONFIG,
    }
    return config_map.get(section, {})

def validate_config():
    """Validate configuration"""
    errors = []
    
    # Check data files
    for key, path in DATA_PATHS.items():
        if 'csv' in key and not os.path.exists(path):
            errors.append(f"Missing data file: {path}")
    
    # Check TMDB API key (optional)
    if not TMDB_API_KEY:
        print("⚠️  Warning: TMDB_API_KEY not set. Posters won't load.")
    
    return errors

if __name__ == '__main__':
    # Validate configuration
    errors = validate_config()
    if errors:
        print("Configuration errors:")
        for error in errors:
            print(f"  - {error}")
    else:
        print("✓ Configuration is valid")
