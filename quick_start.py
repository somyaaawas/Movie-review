#!/usr/bin/env python3
"""
Quick Start Script
Automated setup and initialization for Netflix Recommendation System
"""

import os
import sys
import subprocess
import platform

def print_header(text):
    """Print formatted header"""
    print("\n" + "=" * 80)
    print(f"  {text}")
    print("=" * 80 + "\n")

def print_step(step_num, text):
    """Print step"""
    print(f"[{step_num}] {text}")

def check_python_version():
    """Check Python version"""
    print_step(1, "Checking Python version...")
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"❌ Python 3.8+ required. Found: {version.major}.{version.minor}")
        return False
    print(f"✓ Python {version.major}.{version.minor} detected")
    return True

def create_virtual_env():
    """Create virtual environment"""
    print_step(2, "Creating virtual environment...")
    
    if os.path.exists('venv'):
        print("✓ Virtual environment already exists")
        return True
    
    try:
        subprocess.run([sys.executable, '-m', 'venv', 'venv'], check=True)
        print("✓ Virtual environment created")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to create virtual environment")
        return False

def get_pip_command():
    """Get pip command for current OS"""
    if platform.system() == 'Windows':
        return 'venv\\Scripts\\pip'
    else:
        return 'venv/bin/pip'

def install_requirements():
    """Install requirements"""
    print_step(3, "Installing dependencies...")
    
    pip_cmd = get_pip_command()
    
    try:
        subprocess.run([pip_cmd, 'install', '--upgrade', 'pip'], check=True)
        subprocess.run([pip_cmd, 'install', '-r', 'requirements.txt'], check=True)
        print("✓ Dependencies installed")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        return False

def check_dataset():
    """Check if dataset exists"""
    print_step(4, "Checking dataset...")
    
    movies_file = 'dataset/tmdb_5000_movies.csv'
    credits_file = 'dataset/tmdb_5000_credits.csv'
    
    if os.path.exists(movies_file) and os.path.exists(credits_file):
        print("✓ Dataset files found")
        return True
    else:
        print("⚠️  Dataset files not found")
        print("   Please download from: https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata")
        print("   Extract to: dataset/")
        return False

def train_model():
    """Train the model"""
    print_step(5, "Training recommendation model...")
    
    if os.path.exists('movies.pkl') and os.path.exists('similarity.pkl'):
        print("✓ Model files already exist")
        return True
    
    python_cmd = 'venv\\Scripts\\python' if platform.system() == 'Windows' else 'venv/bin/python'
    
    try:
        subprocess.run([python_cmd, 'recommendation_model.py'], check=True)
        print("✓ Model trained successfully")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to train model")
        return False

def setup_env_file():
    """Setup .env file"""
    print_step(6, "Setting up environment variables...")
    
    if os.path.exists('.env'):
        print("✓ .env file already exists")
        return True
    
    if os.path.exists('.env.example'):
        try:
            with open('.env.example', 'r') as f:
                content = f.read()
            with open('.env', 'w') as f:
                f.write(content)
            print("✓ .env file created from template")
            print("  ⚠️  Please add your TMDB_API_KEY to .env")
            return True
        except Exception as e:
            print(f"❌ Failed to create .env: {e}")
            return False
    
    return True

def print_next_steps():
    """Print next steps"""
    print_header("🎉 Setup Complete!")
    
    print("Next steps:")
    print("1. Add your TMDB API key to .env (optional, for poster fetching)")
    print("2. Run the app:")
    
    if platform.system() == 'Windows':
        print("   venv\\Scripts\\streamlit run app.py")
    else:
        print("   source venv/bin/activate")
        print("   streamlit run app.py")
    
    print("\n3. Open http://localhost:8501 in your browser")
    print("\nHappy recommending! 🎬🍿\n")

def main():
    """Main setup function"""
    print_header("🎬 Netflix Recommendation System - Quick Start")
    
    steps = [
        ("Python Version", check_python_version),
        ("Virtual Environment", create_virtual_env),
        ("Dependencies", install_requirements),
        ("Dataset", check_dataset),
        ("Model Training", train_model),
        ("Environment Setup", setup_env_file),
    ]
    
    for step_name, step_func in steps:
        if not step_func():
            print(f"\n❌ Setup failed at: {step_name}")
            print("Please check the error messages above and try again.")
            return False
    
    print_next_steps()
    return True

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)
