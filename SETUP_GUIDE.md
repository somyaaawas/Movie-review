# 🚀 Complete Setup Guide

## Quick Start (5 minutes)

### 1. Prerequisites Check
```bash
python3 --version  # Should be 3.8+
pip --version      # Should be 20.0+
```

### 2. Clone & Setup
```bash
git clone https://github.com/yourusername/Netflix-Recommendation-System.git
cd Netflix-Recommendation-System
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Download Dataset
1. Go to [Kaggle TMDB Dataset](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata)
2. Download the CSV files
3. Extract to `dataset/` folder

### 5. Train Model
```bash
python recommendation_model.py
```

### 6. Run App
```bash
streamlit run app.py
```

---

## Detailed Setup Instructions

### Step 1: Environment Setup

#### macOS/Linux
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Verify activation (should show (venv) prefix)
which python
```

#### Windows
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Verify activation (should show (venv) prefix)
where python
```

### Step 2: Install Dependencies

```bash
# Upgrade pip
pip install --upgrade pip

# Install requirements
pip install -r requirements.txt

# Verify installation
pip list
```

### Step 3: Dataset Setup

#### Option A: Download from Kaggle (Recommended)

1. Create Kaggle account at https://www.kaggle.com
2. Go to [TMDB Dataset](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata)
3. Click "Download" button
4. Extract files to `dataset/` folder

```bash
# Verify dataset files
ls -la dataset/
# Should show:
# - tmdb_5000_movies.csv
# - tmdb_5000_credits.csv
```

#### Option B: Using Kaggle API

```bash
# Install Kaggle CLI
pip install kaggle

# Setup API credentials
# 1. Go to https://www.kaggle.com/settings/account
# 2. Click "Create New API Token"
# 3. Place kaggle.json in ~/.kaggle/

# Download dataset
kaggle datasets download -d tmdb/tmdb-movie-metadata
unzip tmdb-movie-metadata.zip -d dataset/
```

### Step 4: Model Training

```bash
# Train the recommendation model
python recommendation_model.py

# This will:
# - Load datasets
# - Preprocess data
# - Engineer features
# - Build similarity matrix
# - Save models (movies.pkl, similarity.pkl)

# Expected output:
# Loading datasets...
# Loaded 5000 movies
# Preprocessing data...
# Preprocessed 5000 movies
# Engineering features...
# Building similarity matrix...
# Similarity matrix shape: (5000, 5000)
# Model training completed!
# Saving model...
# Model saved to ./movies.pkl and ./similarity.pkl
```

### Step 5: TMDB API Setup (Optional)

For fetching movie posters:

1. Go to [TMDB API](https://www.themoviedb.org/settings/api)
2. Create account and request API key
3. Create `.env` file:

```bash
# Create .env file
cat > .env << EOF
TMDB_API_KEY=your_api_key_here
EOF
```

Or copy from template:
```bash
cp .env.example .env
# Edit .env and add your API key
```

### Step 6: Run the Application

```bash
# Start Streamlit app
streamlit run app.py

# App will open at http://localhost:8501
```

---

## Troubleshooting

### Issue: "No module named 'pandas'"

**Solution:**
```bash
# Ensure virtual environment is activated
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Reinstall requirements
pip install -r requirements.txt
```

### Issue: "FileNotFoundError: dataset/tmdb_5000_movies.csv"

**Solution:**
```bash
# Verify dataset files exist
ls -la dataset/

# If missing, download from Kaggle
# Place files in dataset/ folder
```

### Issue: "Model files not found"

**Solution:**
```bash
# Retrain the model
python recommendation_model.py

# Verify pickle files created
ls -la *.pkl
```

### Issue: "Posters not loading"

**Solution:**
1. Check TMDB API key in `.env`
2. Verify internet connection
3. Check API rate limits (40 requests/10 seconds)
4. App works without posters (graceful fallback)

### Issue: "Streamlit not found"

**Solution:**
```bash
# Ensure virtual environment is activated
source venv/bin/activate

# Reinstall Streamlit
pip install streamlit==1.28.1
```

### Issue: "Port 8501 already in use"

**Solution:**
```bash
# Use different port
streamlit run app.py --server.port 8502
```

---

## Project Structure Verification

After setup, verify this structure:

```
Netflix-Recommendation-System/
├── dataset/
│   ├── tmdb_5000_movies.csv          ✓ Downloaded
│   └── tmdb_5000_credits.csv         ✓ Downloaded
├── notebooks/
│   └── data_exploration.py           ✓ Included
├── app.py                            ✓ Included
├── recommendation_model.py           ✓ Included
├── movies.pkl                        ✓ Generated after training
├── similarity.pkl                    ✓ Generated after training
├── requirements.txt                  ✓ Included
├── README.md                         ✓ Included
├── SETUP_GUIDE.md                    ✓ This file
├── .env                              ✓ Create manually
├── .env.example                      ✓ Included
├── .gitignore                        ✓ Included
└── venv/                             ✓ Created locally
```

---

## Testing the Setup

### Test 1: Python Environment
```bash
python -c "import pandas; print(f'Pandas {pandas.__version__}')"
python -c "import sklearn; print(f'Scikit-learn {sklearn.__version__}')"
python -c "import streamlit; print(f'Streamlit {streamlit.__version__}')"
```

### Test 2: Dataset Loading
```bash
python -c "
import pandas as pd
movies = pd.read_csv('dataset/tmdb_5000_movies.csv')
print(f'Loaded {len(movies)} movies')
"
```

### Test 3: Model Training
```bash
python recommendation_model.py
```

### Test 4: App Launch
```bash
streamlit run app.py
```

---

## Performance Optimization

### For Faster Training
```python
# In recommendation_model.py, reduce features:
tfidf = TfidfVectorizer(
    max_features=2000,  # Reduced from 5000
    stop_words='english'
)
```

### For Lower Memory Usage
```python
# Use sparse matrices
from scipy.sparse import csr_matrix
similarity_matrix = csr_matrix(similarity_matrix)
```

### For Faster Recommendations
```python
# Use approximate nearest neighbors
from sklearn.neighbors import NearestNeighbors
knn = NearestNeighbors(n_neighbors=10, metric='cosine')
```

---

## Deployment

### Deploy on Streamlit Cloud

1. Push to GitHub
2. Go to https://streamlit.io/cloud
3. Click "New app"
4. Select repository
5. Set environment variables
6. Deploy!

### Deploy on Heroku

```bash
# Create Procfile
echo "web: streamlit run app.py --logger.level=error" > Procfile

# Create runtime.txt
echo "python-3.10.0" > runtime.txt

# Deploy
git push heroku main
```

---

## Next Steps

1. ✅ Complete setup
2. 📊 Explore data: `python notebooks/data_exploration.py`
3. 🎯 Test recommendations
4. 🎨 Customize UI
5. 🚀 Deploy to cloud
6. 📈 Add more features

---

## Support

For issues:
1. Check this guide
2. Review README.md
3. Check code comments
4. Open GitHub issue

Happy coding! 🎬
