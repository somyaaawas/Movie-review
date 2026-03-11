# 🚀 How to Push to GitHub

The code is ready to push to your GitHub repository. Follow these steps:

## Option 1: Using Personal Access Token (Recommended)

### Step 1: Create a Personal Access Token
1. Go to: https://github.com/settings/tokens
2. Click "Generate new token" → "Generate new token (classic)"
3. Give it a name: "Netflix Recommendation System"
4. Select scopes:
   - ✅ `repo` (Full control of private repositories)
   - ✅ `workflow` (Update GitHub Action workflows)
5. Click "Generate token"
6. **Copy the token** (you won't see it again!)

### Step 2: Push to GitHub
Run these commands in the Netflix-Recommendation-System folder:

```bash
# Set the remote URL with token
git remote set-url origin https://<YOUR_TOKEN>@github.com/somyaaawas/Movie-review.git

# Push to GitHub
git push -u origin main
```

Replace `<YOUR_TOKEN>` with your actual token.

---

## Option 2: Using SSH (Alternative)

### Step 1: Generate SSH Key
```bash
ssh-keygen -t ed25519 -C "your-email@example.com"
```

### Step 2: Add SSH Key to GitHub
1. Go to: https://github.com/settings/keys
2. Click "New SSH key"
3. Paste your public key (from `~/.ssh/id_ed25519.pub`)
4. Click "Add SSH key"

### Step 3: Update Remote and Push
```bash
git remote set-url origin git@github.com:somyaaawas/Movie-review.git
git push -u origin main
```

---

## Option 3: Using GitHub CLI

### Step 1: Install GitHub CLI
```bash
brew install gh  # macOS
```

### Step 2: Authenticate
```bash
gh auth login
```

### Step 3: Push
```bash
git push -u origin main
```

---

## Verify Push

After pushing, verify on GitHub:
1. Go to: https://github.com/somyaaawas/Movie-review
2. You should see all the files uploaded
3. Check the commit history

---

## What Gets Pushed

✅ All Python files (app.py, recommendation_model.py, etc.)
✅ All documentation (README.md, SETUP_GUIDE.md, etc.)
✅ Configuration files (.env.example, requirements.txt, etc.)
✅ Notebooks and utilities
✅ .gitignore (excludes large files like dataset and pkl files)

❌ NOT pushed (due to .gitignore):
- `dataset/` (CSV files - too large)
- `*.pkl` files (model files - too large)
- `venv/` (virtual environment)
- `.env` (sensitive data)
- `__pycache__/` (Python cache)

---

## After Pushing

### Update README on GitHub
1. Go to your repository
2. Edit README.md
3. Add a note about downloading the dataset

### Add .gitignore Note
The `.gitignore` file already excludes:
- Large dataset files
- Trained model files
- Virtual environment
- Environment variables

Users will need to:
1. Download dataset from Kaggle
2. Run `python recommendation_model.py` to train
3. Run `streamlit run app.py` to start

---

## Troubleshooting

### "Authentication failed"
- Use Personal Access Token instead of password
- Make sure token has `repo` scope

### "Permission denied (publickey)"
- Check SSH key is added to GitHub
- Run `ssh -T git@github.com` to test

### "Repository not found"
- Verify repository URL is correct
- Check repository exists on GitHub
- Ensure you have access

---

## Next Steps

After successful push:

1. ✅ Repository is on GitHub
2. ✅ Code is backed up
3. ✅ Ready for portfolio
4. ✅ Can share with others
5. ✅ Can deploy from GitHub

---

**Your Netflix Recommendation System is ready for the world! 🎬**
