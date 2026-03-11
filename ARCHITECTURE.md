# 🏗️ System Architecture

## Overview

The Netflix Recommendation System follows a modular, scalable architecture designed for production deployment.

```
┌─────────────────────────────────────────────────────────────┐
│                    Streamlit Web App (app.py)               │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  UI Layer: Netflix-style Interface                   │   │
│  │  - Movie Selection & Search                          │   │
│  │  - Recommendation Display                            │   │
│  │  - Trending & Genre Browsing                         │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│              Model Layer (recommendation_model.py)          │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  MovieRecommendationModel Class                      │   │
│  │  - Data Loading & Merging                            │   │
│  │  - Preprocessing & Cleaning                          │   │
│  │  - Feature Engineering                               │   │
│  │  - TF-IDF Vectorization                              │   │
│  │  - Similarity Computation                            │   │
│  │  - Recommendation Generation                         │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│              Data Layer (dataset/)                          │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  TMDB Dataset                                        │   │
│  │  - tmdb_5000_movies.csv (5000 movies)               │   │
│  │  - tmdb_5000_credits.csv (cast & crew)              │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│              Persistence Layer (*.pkl)                      │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  Trained Models                                      │   │
│  │  - movies.pkl (processed data)                       │   │
│  │  - similarity.pkl (similarity matrix)                │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

## Component Details

### 1. UI Layer (app.py)

**Responsibilities:**
- User interface rendering
- Input handling
- Output display
- API integration

**Key Features:**
- Netflix-style CSS styling
- Responsive grid layout
- Tab-based navigation
- Movie card components
- Poster fetching

**Technologies:**
- Streamlit
- Custom CSS
- Requests library
- Pillow for image handling

### 2. Model Layer (recommendation_model.py)

**Class: MovieRecommendationModel**

**Methods:**

| Method | Purpose | Input | Output |
|--------|---------|-------|--------|
| `load_data()` | Load and merge datasets | CSV paths | Merged DataFrame |
| `preprocess_data()` | Clean and prepare data | DataFrame | Cleaned DataFrame |
| `feature_engineering()` | Extract and combine features | DataFrame | Enhanced DataFrame |
| `build_similarity_matrix()` | Create TF-IDF and similarity | DataFrame | Similarity matrix |
| `train()` | Complete training pipeline | CSV paths | Trained model |
| `get_recommendations()` | Get similar movies | Movie title | List of recommendations |
| `get_trending_movies()` | Get popular movies | Num movies | List of trending movies |
| `get_movies_by_genre()` | Filter by genre | Genre, num | List of movies |
| `save_model()` | Save trained model | File paths | Pickle files |
| `load_model()` | Load trained model | File paths | Loaded model |

### 3. Data Processing Pipeline

```
Raw Data
   ↓
[Load Data] → Merge movies + credits
   ↓
[Preprocess] → Handle missing values, remove duplicates
   ↓
[Feature Engineering] → Extract genres, keywords, cast, director
   ↓
[Text Processing] → Lowercase, remove stopwords
   ↓
[Vectorization] → TF-IDF (5000 features)
   ↓
[Similarity] → Cosine similarity matrix
   ↓
[Trained Model] → Ready for recommendations
```

### 4. Feature Engineering

**Combined Features:**
```
combined_features = overview + genres + keywords + cast + director
```

**Feature Extraction:**
- **Genres**: Top 3 genres from JSON
- **Keywords**: Top 5 keywords from JSON
- **Cast**: Top 3 actors from JSON
- **Director**: Director name from crew JSON
- **Overview**: Full plot description

### 5. Vectorization & Similarity

**TF-IDF Configuration:**
```python
TfidfVectorizer(
    max_features=5000,      # Top 5000 terms
    stop_words='english',   # Remove common words
    ngram_range=(1, 2)      # Unigrams and bigrams
)
```

**Similarity Metric:**
```
Cosine Similarity = (A · B) / (||A|| × ||B||)
Range: [0, 1]
```

## Data Flow

### Training Flow

```
1. User runs: python recommendation_model.py
   ↓
2. Load datasets from CSV files
   ↓
3. Merge on 'title' column
   ↓
4. Clean data (handle NaN, duplicates)
   ↓
5. Extract features from JSON columns
   ↓
6. Combine features into single text field
   ↓
7. Vectorize using TF-IDF
   ↓
8. Compute cosine similarity matrix
   ↓
9. Save models to pickle files
   ↓
10. Ready for inference
```

### Inference Flow

```
1. User selects movie in Streamlit app
   ↓
2. App loads trained model from pickle
   ↓
3. Get movie index from title
   ↓
4. Retrieve similarity scores for that movie
   ↓
5. Sort by similarity (descending)
   ↓
6. Return top N recommendations
   ↓
7. Fetch posters from TMDB API
   ↓
8. Display in UI
```

## File Structure

```
Netflix-Recommendation-System/
│
├── app.py                          # Streamlit web application
├── recommendation_model.py         # ML model and training
├── config.py                       # Configuration management
├── utils.py                        # Utility functions
│
├── dataset/                        # Data directory
│   ├── tmdb_5000_movies.csv       # Movie metadata
│   └── tmdb_5000_credits.csv      # Cast and crew
│
├── notebooks/                      # Jupyter notebooks
│   └── data_exploration.py        # EDA script
│
├── movies.pkl                      # Trained model (movies data)
├── similarity.pkl                  # Trained model (similarity matrix)
│
├── requirements.txt                # Python dependencies
├── README.md                       # Project documentation
├── SETUP_GUIDE.md                 # Installation guide
├── ARCHITECTURE.md                # This file
├── .env.example                   # Environment template
├── .gitignore                     # Git ignore rules
└── venv/                          # Virtual environment
```

## Technology Stack

### Backend
- **Python 3.8+**: Core language
- **Pandas**: Data manipulation
- **NumPy**: Numerical computing
- **Scikit-learn**: Machine learning

### Frontend
- **Streamlit**: Web framework
- **HTML/CSS**: Styling
- **Pillow**: Image processing

### APIs & Services
- **TMDB API**: Movie data and posters
- **Requests**: HTTP client

### Data Storage
- **CSV**: Raw data
- **Pickle**: Model serialization

## Performance Characteristics

### Training
- **Time**: ~2-5 minutes (depends on hardware)
- **Memory**: ~500MB
- **Output Size**: ~50MB (pickle files)

### Inference
- **Recommendation Time**: < 100ms
- **API Request Time**: ~1-2 seconds (poster fetching)
- **Memory Usage**: ~200MB (loaded model)

### Scalability
- **Current Capacity**: 5,000 movies
- **Similarity Matrix**: 5,000 × 5,000 (25M elements)
- **Vectorization**: 5,000 features per movie

## Security Considerations

### API Keys
- Store TMDB API key in `.env`
- Never commit `.env` to version control
- Use environment variables for deployment

### Data Privacy
- No user data collection
- No tracking or analytics
- Local model inference

### Input Validation
- Validate movie titles
- Handle missing data gracefully
- Error handling for API failures

## Deployment Architecture

### Local Development
```
Developer Machine
    ↓
Virtual Environment
    ↓
Streamlit Dev Server (localhost:8501)
```

### Cloud Deployment (Streamlit Cloud)
```
GitHub Repository
    ↓
Streamlit Cloud
    ↓
Public URL
    ↓
Users
```

### Docker Deployment
```
Dockerfile
    ↓
Docker Image
    ↓
Container Registry
    ↓
Cloud Platform (AWS, GCP, Azure)
```

## Caching Strategy

### Streamlit Caching
```python
@st.cache_resource
def load_model():
    # Load model once, reuse across sessions
    return model
```

### Benefits
- Faster app startup
- Reduced memory usage
- Better user experience

## Error Handling

### Data Loading Errors
- Missing CSV files → Display error message
- Corrupted data → Skip invalid rows
- Merge failures → Log and continue

### Model Errors
- Missing pickle files → Prompt to train
- Corrupted models → Retrain
- Invalid movie title → Show available movies

### API Errors
- Network timeout → Graceful fallback
- Invalid API key → Skip poster fetching
- Rate limiting → Implement backoff

## Future Enhancements

### Short Term
- [ ] Add user ratings
- [ ] Implement search functionality
- [ ] Add movie details modal
- [ ] Improve UI responsiveness

### Medium Term
- [ ] Collaborative filtering
- [ ] Hybrid recommendation system
- [ ] User preference learning
- [ ] Watchlist feature

### Long Term
- [ ] Real-time model updates
- [ ] A/B testing framework
- [ ] Advanced analytics
- [ ] Mobile app

## Monitoring & Logging

### Metrics to Track
- Recommendation latency
- API success rate
- User engagement
- Model performance

### Logging
```python
import logging
logger = logging.getLogger(__name__)
logger.info("Model loaded successfully")
```

## Testing Strategy

### Unit Tests
- Test individual functions
- Mock external APIs
- Validate data processing

### Integration Tests
- Test end-to-end flow
- Verify model training
- Check API integration

### Performance Tests
- Benchmark recommendation speed
- Memory profiling
- Load testing

## Conclusion

This architecture provides a scalable, maintainable foundation for the Netflix Recommendation System. It separates concerns into distinct layers, making it easy to modify, test, and deploy.
