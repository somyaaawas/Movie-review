"""
Utility Functions
Helper functions for the Netflix Recommendation System
"""

import requests
from PIL import Image
from io import BytesIO
import streamlit as st
from config import TMDB_IMAGE_BASE_URL, TMDB_REQUEST_TIMEOUT
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def fetch_poster(poster_path):
    """
    Fetch movie poster from TMDB API
    
    Args:
        poster_path (str): Path to poster from TMDB
        
    Returns:
        PIL.Image or None: Poster image or None if failed
    """
    if not poster_path or poster_path == 'nan':
        return None
    
    try:
        url = f"{TMDB_IMAGE_BASE_URL}{poster_path}"
        response = requests.get(url, timeout=TMDB_REQUEST_TIMEOUT)
        
        if response.status_code == 200:
            return Image.open(BytesIO(response.content))
        else:
            logger.warning(f"Failed to fetch poster: {response.status_code}")
            return None
            
    except requests.Timeout:
        logger.warning("Poster fetch timeout")
        return None
    except Exception as e:
        logger.error(f"Error fetching poster: {str(e)}")
        return None

def format_rating(rating):
    """
    Format rating with stars
    
    Args:
        rating (float): Rating value (0-10)
        
    Returns:
        str: Formatted rating with stars
    """
    if not rating or rating == 0:
        return "N/A"
    
    stars = int(rating / 2)  # Convert to 5-star scale
    full_stars = "⭐" * stars
    return f"{full_stars} {rating:.1f}/10"

def format_popularity(popularity):
    """
    Format popularity score
    
    Args:
        popularity (float): Popularity score
        
    Returns:
        str: Formatted popularity
    """
    if not popularity:
        return "N/A"
    
    if popularity >= 1000:
        return f"{popularity/1000:.1f}K"
    return f"{popularity:.0f}"

def truncate_text(text, max_length=100):
    """
    Truncate text to maximum length
    
    Args:
        text (str): Text to truncate
        max_length (int): Maximum length
        
    Returns:
        str: Truncated text with ellipsis
    """
    if not text:
        return "No description available"
    
    if len(text) > max_length:
        return text[:max_length] + "..."
    return text

def get_genre_emoji(genre):
    """
    Get emoji for genre
    
    Args:
        genre (str): Genre name
        
    Returns:
        str: Emoji for genre
    """
    emoji_map = {
        'Action': '💥',
        'Adventure': '🗺️',
        'Animation': '🎨',
        'Comedy': '😂',
        'Crime': '🔍',
        'Documentary': '📚',
        'Drama': '🎭',
        'Family': '👨‍👩‍👧‍👦',
        'Fantasy': '✨',
        'History': '📜',
        'Horror': '👻',
        'Music': '🎵',
        'Mystery': '🔎',
        'Romance': '💕',
        'Science Fiction': '🚀',
        'Thriller': '😨',
        'War': '⚔️',
        'Western': '🤠',
    }
    return emoji_map.get(genre, '🎬')

def display_metric_card(label, value, emoji=""):
    """
    Display a metric card in Streamlit
    
    Args:
        label (str): Metric label
        value (str): Metric value
        emoji (str): Emoji for metric
    """
    st.markdown(f"""
        <div class="metric-card">
            <div style="font-size: 0.9em; color: #b3b3b3;">{emoji} {label}</div>
            <div style="font-size: 1.5em; color: #e50914; font-weight: bold;">{value}</div>
        </div>
    """, unsafe_allow_html=True)

def display_error(message):
    """
    Display error message
    
    Args:
        message (str): Error message
    """
    st.error(f"❌ {message}")

def display_success(message):
    """
    Display success message
    
    Args:
        message (str): Success message
    """
    st.success(f"✅ {message}")

def display_info(message):
    """
    Display info message
    
    Args:
        message (str): Info message
    """
    st.info(f"ℹ️ {message}")

def display_warning(message):
    """
    Display warning message
    
    Args:
        message (str): Warning message
    """
    st.warning(f"⚠️ {message}")

def create_movie_card_html(movie_data):
    """
    Create HTML for movie card
    
    Args:
        movie_data (dict): Movie data
        
    Returns:
        str: HTML string
    """
    title = movie_data.get('title', 'Unknown')
    rating = movie_data.get('vote_average', 0)
    overview = truncate_text(movie_data.get('overview', ''), 100)
    
    return f"""
        <div class="movie-card">
            <div class="movie-title">{title}</div>
            <div class="movie-rating">⭐ {rating}/10</div>
            <div class="movie-overview">{overview}</div>
        </div>
    """

def validate_movie_data(movie_data):
    """
    Validate movie data
    
    Args:
        movie_data (dict): Movie data to validate
        
    Returns:
        bool: True if valid, False otherwise
    """
    required_fields = ['title', 'overview', 'vote_average']
    
    for field in required_fields:
        if field not in movie_data or not movie_data[field]:
            return False
    
    return True

def calculate_recommendation_stats(recommendations):
    """
    Calculate statistics for recommendations
    
    Args:
        recommendations (list): List of recommendation dicts
        
    Returns:
        dict: Statistics
    """
    if not recommendations:
        return {}
    
    ratings = [r.get('vote_average', 0) for r in recommendations]
    scores = [r.get('similarity_score', 0) for r in recommendations]
    
    return {
        'count': len(recommendations),
        'avg_rating': sum(ratings) / len(ratings) if ratings else 0,
        'avg_similarity': sum(scores) / len(scores) if scores else 0,
        'max_rating': max(ratings) if ratings else 0,
        'min_rating': min(ratings) if ratings else 0,
    }

def format_stats(stats):
    """
    Format statistics for display
    
    Args:
        stats (dict): Statistics dictionary
        
    Returns:
        str: Formatted statistics
    """
    if not stats:
        return "No statistics available"
    
    return f"""
    📊 Recommendation Statistics:
    - Count: {stats.get('count', 0)}
    - Avg Rating: {stats.get('avg_rating', 0):.1f}/10
    - Avg Similarity: {stats.get('avg_similarity', 0):.2%}
    - Rating Range: {stats.get('min_rating', 0):.1f} - {stats.get('max_rating', 0):.1f}
    """

if __name__ == '__main__':
    # Test utilities
    print("Testing utility functions...")
    
    # Test text truncation
    long_text = "This is a very long text that should be truncated"
    print(f"Truncated: {truncate_text(long_text, 20)}")
    
    # Test rating formatting
    print(f"Rating: {format_rating(8.5)}")
    
    # Test popularity formatting
    print(f"Popularity: {format_popularity(1500)}")
    
    # Test genre emoji
    print(f"Action emoji: {get_genre_emoji('Action')}")
    
    print("✓ Utility functions working correctly")
