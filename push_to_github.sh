#!/bin/bash

# Netflix Recommendation System - GitHub Push Script
# This script helps push your code to GitHub

echo "🚀 Netflix Recommendation System - GitHub Push"
echo "=============================================="
echo ""

# Check if git is initialized
if [ ! -d ".git" ]; then
    echo "❌ Git not initialized. Run: git init"
    exit 1
fi

# Get GitHub token
echo "📝 Enter your GitHub Personal Access Token:"
echo "   (Get it from: https://github.com/settings/tokens)"
read -s GITHUB_TOKEN

if [ -z "$GITHUB_TOKEN" ]; then
    echo "❌ Token is required"
    exit 1
fi

# Set remote URL with token
echo ""
echo "🔗 Setting up remote URL..."
git remote remove origin 2>/dev/null
git remote add origin https://${GITHUB_TOKEN}@github.com/somyaaawas/Movie-review.git

# Push to GitHub
echo "📤 Pushing to GitHub..."
git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Successfully pushed to GitHub!"
    echo "📍 Repository: https://github.com/somyaaawas/Movie-review"
    echo ""
    echo "🎉 Your Netflix Recommendation System is now on GitHub!"
else
    echo ""
    echo "❌ Push failed. Check your token and try again."
    exit 1
fi
