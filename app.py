"""
Netflix Movie Recommendation System - Streamlit Web App
Interactive UI for movie recommendations with Netflix-style design
"""

import streamlit as st
import pandas as pd
import pickle
import requests
from PIL import Image
from io import BytesIO
import os
from recommendation_model import MovieRecommendationModel

# Page configuration
st.set_page_config(
    page_title="Netflix Recommendation System",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Netflix-style UI
st.markdown("""
    <style>
    * {
        margin: 0;
        padding: 0;
    }
    
    body {
        background-color: #141414;
        color: #ffffff;
    }
    
    .main {
        background-color: #141414;
    }
    
    .stApp {
        background-color: #141414;
    }
    
    /* Header styling */
    .netflix-header {
        background: linear-gradient(135deg, #e50914 0%, #831010 100%);
        padding: 20px;
        border-radius: 10px;
        margin-bottom: 30px;
        text-align: center;
    }
    
    .netflix-header h1 {
        color: white;
        font-size: 2.5em;
        font-weight: bold;
        margin: 0;
    }
    
    /* Movie card styling */
    .movie-card {
        background-color: #2f2f2f;
        border-radius: 8px;
        padding: 15px;
        margin: 10px 0;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        border: 1px solid #404040;
    }
    
    .movie-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 16px rgba(229, 9, 20, 0.3);
    }
    
    .movie-title {
        color: #e50914;
        font-size: 1.2em;
        font-weight: bold;
        margin-bottom: 8px;
    }
    
    .movie-rating {
        color: #ffd700;
        font-size: 0.9em;
        margin-bottom: 8px;
    }
    
    .movie-overview {
        color: #b3b3b3;
        font-size: 0.85em;
        line-height: 1.4;
    }
    
    /* Section headers */
    .section-header {
        color: #e50914;
        font-size: 1.8em;
        font-weight: bold;
        margin-top: 30px;
        margin-bottom: 20px;
        border-bottom: 2px solid #e50914;
        padding-bottom: 10px;
    }
    
    /* Search and filter styling */
    .search-container {
        background-color: #2f2f2f;
        padding: 20px;
        border-radius: 8px;
        margin-bottom: 20px;
        border: 1px solid #404040;
    }
    
    /* Button styling */
    .stButton > button {
        background-color: #e50914;
        color: white;
        border: none;
        padding: 10px 30px;
        border-radius: 5px;
        font-weight: bold;
        transition: background-color 0.3s ease;
    }
    
    .stButton > button:hover {
        background-color: #b20710;
    }
    
    /* Sidebar styling */
    .sidebar .sidebar-content {
        background-color: #1f1f1f;
    }
    
    /* Metric styling */
    .metric-card {
        background-color: #2f2f2f;
        padding: 15px;
        border-radius: 8px;
        border-left: 4px solid #e50914;
    }
    </style>
""", unsafe_allow_html=True)

# TMDB API configuration
TMDB_API_KEY = os.getenv('TMDB_API_KEY', 'YOUR_API_KEY_HERE')
TMDB_IMAGE_BASE_URL = 'https://image.tmdb.org/t/p/w500'

@st.cache_resource
def load_model():
    """Load the trained recommendation model"""
    try:
        model = MovieRecommendationModel()
        model.load_model('movies.pkl', 'similarity.pkl')
        return model
    except FileNotFoundError:
        st.error("Model files not found. Please run the training script first.")
        return None

def fetch_poster(poster_path):
    """Fetch movie poster from TMDB"""
    if not poster_path or poster_path == 'nan':
        return None
    
    try:
        url = f"{TMDB_IMAGE_BASE_URL}{poster_path}"
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            return Image.open(BytesIO(response.content))
    except:
        pass
    return None

def display_movie_card(col, movie_data):
    """Display a single movie card"""
    with col:
        st.markdown(f"""
            <div class="movie-card">
                <div class="movie-title">{movie_data['title']}</div>
                <div class="movie-rating">⭐ {movie_data.get('vote_average', 'N/A')}/10</div>
                <div class="movie-overview">{movie_data.get('overview', 'No description available')}</div>
            </div>
        """, unsafe_allow_html=True)
        
        # Display poster
        poster = fetch_poster(movie_data.get('poster_path'))
        if poster:
            st.image(poster, use_column_width=True)
        else:
            st.info("Poster not available")

def main():
    """Main Streamlit application"""
    
    # Load model
    model = load_model()
    if model is None:
        return
    
    # Header
    st.markdown("""
        <div class="netflix-header">
            <h1>🎬 Netflix Movie Recommendation System</h1>
            <p style="color: #b3b3b3; margin-top: 10px;">Discover movies you'll love based on your preferences</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.markdown("### ⚙️ Settings")
        num_recommendations = st.slider(
            "Number of recommendations",
            min_value=5,
            max_value=20,
            value=10,
            step=1
        )
        
        st.markdown("---")
        st.markdown("### 📊 About")
        st.info("""
        This recommendation system uses:
        - **TF-IDF Vectorization** for text processing
        - **Cosine Similarity** for movie matching
        - **Content-Based Filtering** approach
        """)
    
    # Main tabs
    tab1, tab2, tab3, tab4 = st.tabs([
        "🎯 Get Recommendations",
        "🔥 Trending Movies",
        "🎭 Browse by Genre",
        "📚 About"
    ])
    
    # Tab 1: Recommendations
    with tab1:
        st.markdown('<div class="section-header">🎯 Find Similar Movies</div>', unsafe_allow_html=True)
        
        col1, col2 = st.columns([3, 1])
        
        with col1:
            selected_movie = st.selectbox(
                "Select a movie:",
                options=sorted(model.movie_index.index.tolist()),
                key="movie_select"
            )
        
        with col2:
            search_button = st.button("🔍 Recommend", use_container_width=True)
        
        if search_button and selected_movie:
            with st.spinner(f"Finding movies similar to '{selected_movie}'..."):
                recommendations = model.get_recommendations(
                    selected_movie,
                    num_recommendations=num_recommendations
                )
            
            if recommendations:
                st.success(f"Found {len(recommendations)} recommendations!")
                
                # Display recommendations in grid
                cols = st.columns(5)
                for idx, movie in enumerate(recommendations):
                    col_idx = idx % 5
                    display_movie_card(cols[col_idx], movie)
            else:
                st.warning("No recommendations found for this movie.")
    
    # Tab 2: Trending Movies
    with tab2:
        st.markdown('<div class="section-header">🔥 Trending Now</div>', unsafe_allow_html=True)
        
        trending_movies = model.get_trending_movies(num_movies=15)
        
        if trending_movies:
            cols = st.columns(5)
            for idx, movie in enumerate(trending_movies):
                col_idx = idx % 5
                display_movie_card(cols[col_idx], movie)
        else:
            st.info("No trending movies available.")
    
    # Tab 3: Browse by Genre
    with tab3:
        st.markdown('<div class="section-header">🎭 Browse by Genre</div>', unsafe_allow_html=True)
        
        genres = ['Action', 'Comedy', 'Drama', 'Horror', 'Romance', 'Thriller', 'Animation']
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            selected_genre = st.selectbox(
                "Select a genre:",
                options=genres,
                key="genre_select"
            )
        
        with col2:
            num_genre_movies = st.number_input(
                "Number of movies",
                min_value=5,
                max_value=20,
                value=10
            )
        
        if st.button("🎬 Browse", use_container_width=True):
            with st.spinner(f"Loading {selected_genre} movies..."):
                genre_movies = model.get_movies_by_genre(
                    selected_genre,
                    num_movies=num_genre_movies
                )
            
            if genre_movies:
                st.success(f"Found {len(genre_movies)} {selected_genre} movies!")
                
                cols = st.columns(5)
                for idx, movie in enumerate(genre_movies):
                    col_idx = idx % 5
                    display_movie_card(cols[col_idx], movie)
            else:
                st.warning(f"No {selected_genre} movies found.")
    
    # Tab 4: About
    with tab4:
        st.markdown('<div class="section-header">📚 About This Project</div>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            ### How It Works
            
            This recommendation system uses **content-based filtering** to suggest movies:
            
            1. **Data Processing**: Combines movie metadata (overview, genres, cast, keywords)
            2. **Text Vectorization**: Converts text to numerical features using TF-IDF
            3. **Similarity Calculation**: Computes cosine similarity between movies
            4. **Ranking**: Returns top N most similar movies
            
            ### Features
            - 🎯 Personalized recommendations
            - 🔥 Trending movies section
            - 🎭 Genre-based browsing
            - 🖼️ Movie posters from TMDB
            - ⭐ Rating and popularity metrics
            """)
        
        with col2:
            st.markdown("""
            ### Technologies Used
            
            - **Python**: Core programming language
            - **Pandas & NumPy**: Data manipulation
            - **Scikit-learn**: Machine learning algorithms
            - **Streamlit**: Web application framework
            - **TMDB API**: Movie data and posters
            
            ### Dataset
            
            - **Movies**: 5,000 movies from TMDB
            - **Features**: Overview, genres, keywords, cast, crew
            - **Metrics**: Rating, popularity, release date
            
            ### Model Performance
            
            - **Vectorization**: TF-IDF with 5,000 features
            - **Similarity Metric**: Cosine Similarity
            - **Recommendation Speed**: < 100ms per query
            """)
        
        st.markdown("---")
        st.markdown("""
        <div style="text-align: center; color: #b3b3b3; margin-top: 30px;">
            <p>Built with ❤️ for Data Science & Machine Learning</p>
            <p>© 2024 Netflix Recommendation System</p>
        </div>
        """, unsafe_allow_html=True)

if __name__ == '__main__':
    main()
