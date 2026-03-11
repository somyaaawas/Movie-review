# 🎬 Netflix Movie Recommendation System

A production-ready content-based movie recommendation system built with Python, Machine Learning, and Streamlit. This project demonstrates advanced data science techniques and is portfolio-ready for Data Science and Machine Learning roles.

## 📋 Project Overview

This system recommends movies based on content similarity using machine learning algorithms. It analyzes movie features like overview, genres, keywords, cast, and director to find similar movies that users might enjoy.

### Key Features

- ✅ **Content-Based Filtering**: Uses TF-IDF vectorization and cosine similarity
- ✅ **10 Movie Recommendations**: Get personalized suggestions instantly
- ✅ **Trending Movies Section**: Discover what's popular right now
- ✅ **Genre Filtering**: Browse movies by your favorite genres
- ✅ **Netflix-Style UI**: Modern, responsive web interface
- ✅ **Movie Posters**: Fetches posters from TMDB API
- ✅ **Rating & Popularity**: View metrics for each movie
- ✅ **Fast Performance**: Recommendations generated in milliseconds

## 🎯 How It Works

### Algorithm Overview

1. **Data Loading & Merging**: Combines TMDB movies and credits datasets
2. **Data Cleaning**: Handles missing values and removes duplicates
3. **Feature Engineering**: Extracts and combines:
   - Movie overview (plot description)
   - Genres (movie categories)
   - Keywords (important terms)
   - Cast (top 3 actors)
   - Director (film director)
4. **Text Processing**: Converts text to lowercase and removes stopwords
5. **TF-IDF Vectorization**: Transforms text into numerical features (5,000 dimensions)
6. **Cosine Similarity**: Computes similarity between all movie pairs
7. **Ranking & Recommendation**: Returns top N most similar movies

### Mathematical Foundation

```
Similarity Score = (A · B) / (||A|| × ||B||)

Where:
- A, B are TF-IDF vectors
- · represents dot product
- ||A||, ||B|| are vector magnitudes
```

## 📊 Dataset Information

### TMDB 5000 Movies Dataset

**Source**: [Kaggle - TMDB 5000 Movie Dataset](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata)

**Files**:
- `tmdb_5000_movies.csv` (5,000 movies)
- `tmdb_5000_credits.csv` (cast and crew information)

**Key Columns**:
- `title`: Movie name
- `overview`: Plot description
- `genres`: Movie categories (JSON format)
- `keywords`: Important keywords (JSON format)
- `cast`: Actor information (JSON format)
- `crew`: Director and other crew (JSON format)
- `vote_average`: IMDb rating (0-10)
- `popularity`: Popularity score
- `poster_path`: Path to movie poster
- `release_date`: Release date

## 🚀 Installation & Setup

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- TMDB API Key (optional, for poster fetching)

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/Netflix-Recommendation-System.git
cd Netflix-Recommendation-System
```

### Step 2: Create Virtual Environment

```bash
# macOS/Linux
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Download Dataset

1. Download from [Kaggle](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata)
2. Extract and place files in `dataset/` folder:
   ```
   dataset/
   ├── tmdb_5000_movies.csv
   └── tmdb_5000_credits.csv
   ```

### Step 5: Train the Model

```bash
python recommendation_model.py
```

This will:
- Load and preprocess the data
- Engineer features
- Build the similarity matrix
- Save `movies.pkl` and `similarity.pkl`

### Step 6: Set TMDB API Key (Optional)

Create a `.env` file in the project root:

```
TMDB_API_KEY=your_api_key_here
```

Get your API key from [TMDB API](https://www.themoviedb.org/settings/api)

## 🎮 How to Run the App

### Start the Streamlit Application

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

### Using the Application

#### 1. Get Recommendations
- Select a movie from the dropdown
- Click "🔍 Recommend" button
- View 10 similar movies with ratings and descriptions
- Adjust the number of recommendations in the sidebar (5-20)

#### 2. Trending Movies
- Browse the "🔥 Trending Now" tab
- See the most popular movies based on popularity score
- View ratings and descriptions

#### 3. Browse by Genre
- Select a genre from the dropdown
- Choose number of movies to display
- Click "🎬 Browse" to see genre-specific movies

#### 4. About Section
- Learn how the system works
- View technologies used
- Understand the dataset

## 📁 Project Structure

```
Netflix-Recommendation-System/
├── dataset/
│   ├── tmdb_5000_movies.csv
│   └── tmdb_5000_credits.csv
├── notebooks/
│   └── (Jupyter notebooks for exploration)
├── app.py                          # Streamlit web application
├── recommendation_model.py         # ML model and training
├── movies.pkl                      # Trained model (movies data)
├── similarity.pkl                  # Trained model (similarity matrix)
├── requirements.txt                # Python dependencies
├── README.md                       # This file
└── .env                           # Environment variables (optional)
```

## 💻 Code Architecture

### `recommendation_model.py`

**Class**: `MovieRecommendationModel`

**Key Methods**:
- `load_data()`: Load and merge datasets
- `preprocess_data()`: Clean and prepare data
- `feature_engineering()`: Extract and combine features
- `build_similarity_matrix()`: Create TF-IDF and similarity matrix
- `train()`: Complete training pipeline
- `get_recommendations()`: Get similar movies
- `get_trending_movies()`: Get popular movies
- `get_movies_by_genre()`: Filter by genre
- `save_model()`: Save trained model
- `load_model()`: Load trained model

### `app.py`

**Features**:
- Netflix-style UI with custom CSS
- 4 main tabs: Recommendations, Trending, Genre Browse, About
- Movie card display with posters
- Responsive grid layout
- Sidebar settings
- Error handling and loading states

## 📊 Performance Metrics

| Metric | Value |
|--------|-------|
| Total Movies | 5,000 |
| TF-IDF Features | 5,000 |
| Similarity Matrix Size | 5,000 × 5,000 |
| Recommendation Speed | < 100ms |
| Model Size | ~50MB |
| Memory Usage | ~500MB |

## 🔧 Technologies Used

### Core Libraries
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computing
- **Scikit-learn**: Machine learning algorithms
- **Streamlit**: Web application framework

### Additional Libraries
- **Requests**: HTTP requests for TMDB API
- **Pillow**: Image processing
- **Python-dotenv**: Environment variable management

### APIs & Services
- **TMDB API**: Movie data and posters
- **Streamlit Cloud**: Deployment (optional)

## 📈 Model Details

### TF-IDF Vectorization
```python
TfidfVectorizer(
    max_features=5000,
    stop_words='english',
    ngram_range=(1, 2)
)
```

### Similarity Metric
- **Algorithm**: Cosine Similarity
- **Range**: 0 to 1 (1 = identical, 0 = completely different)
- **Computation**: O(n²) for n movies

### Feature Combination
```
Combined Features = Overview + Genres + Keywords + Cast + Director
```

## 🎓 Learning Outcomes

This project demonstrates:

1. **Data Science Skills**
   - Data loading and merging
   - Data cleaning and preprocessing
   - Feature engineering
   - Text processing and NLP

2. **Machine Learning Skills**
   - TF-IDF vectorization
   - Cosine similarity computation
   - Content-based filtering
   - Model training and evaluation

3. **Software Engineering Skills**
   - Clean code architecture
   - Object-oriented programming
   - Model serialization (pickle)
   - Error handling

4. **Web Development Skills**
   - Streamlit framework
   - UI/UX design
   - API integration
   - Responsive layouts

## 🚀 Deployment

### Deploy on Streamlit Cloud

1. Push code to GitHub
2. Go to [Streamlit Cloud](https://streamlit.io/cloud)
3. Click "New app"
4. Select your repository and branch
5. Set environment variables (TMDB_API_KEY)
6. Deploy!

### Deploy on Heroku

```bash
# Create Procfile
echo "web: streamlit run app.py" > Procfile

# Deploy
git push heroku main
```

## 🔐 Security Considerations

- Store TMDB API key in environment variables
- Never commit `.env` file to version control
- Validate user inputs
- Handle API errors gracefully
- Rate limit API requests

## 📝 Future Enhancements

- [ ] Collaborative filtering (user-based recommendations)
- [ ] Hybrid recommendation system
- [ ] User ratings and feedback
- [ ] Movie watchlist feature
- [ ] Advanced search filters
- [ ] Recommendation explanation
- [ ] Performance optimization
- [ ] Mobile app version

## 🐛 Troubleshooting

### Model files not found
```bash
# Retrain the model
python recommendation_model.py
```

### Posters not loading
- Check TMDB API key
- Verify internet connection
- Check API rate limits

### Slow recommendations
- Reduce number of features in TF-IDF
- Use approximate nearest neighbors
- Implement caching

### Memory issues
- Reduce dataset size
- Use sparse matrices
- Implement batch processing

## 📚 References

- [TMDB API Documentation](https://developer.themoviedb.org/docs)
- [Scikit-learn Documentation](https://scikit-learn.org/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Content-Based Filtering](https://en.wikipedia.org/wiki/Recommender_system#Content-based_filtering)
- [TF-IDF Vectorization](https://en.wikipedia.org/wiki/Tf%E2%80%93idf)

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

## 👨‍💻 Author

Created as a portfolio project for Data Science and Machine Learning roles.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📞 Contact

For questions or suggestions, please open an issue on GitHub.

---

**⭐ If you found this project helpful, please give it a star!**

**Happy Recommending! 🎬🍿**
