#!/bin/bash

# User Environment Setup Script
# Each training participant runs this after cloning

echo "👋 Welcome to Git Training with Flask Metrics App!"
echo "Setting up your personal development environment..."

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not installed. Please install Python 3 first."
    exit 1
fi

# Create virtual environment
echo "🐍 Creating Python virtual environment..."
python3 -m venv venv
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    source venv/Scripts/activate
else
    source venv/bin/activate
fi

# Install dependencies
echo "📦 Installing Python dependencies..."
pip install -r requirements.txt

# Generate initial data
echo "📊 Generating sample data..."
python generate_data.py

# Get user info for Git configuration
# NOTE: Commented out to allow participants to practice Git commands manually
# echo ""
# echo "🔧 Let's configure Git with your information:"
# read -p "Enter your name: " user_name
# read -p "Enter your email: " user_email

# git config user.name "$user_name"
# git config user.email "$user_email"

# # Create personal feature branch
# echo ""
# echo "🌿 Creating your personal feature branch..."
# # Convert name to lowercase and replace spaces with hyphens
# branch_name=$(echo "$user_name" | tr '[:upper:]' '[:lower:]' | tr ' ' '-')
# feature_branch="feature/${branch_name}-improvements"

# git checkout -b "$feature_branch"

echo ""
echo "✅ Setup complete! Here's what we've done:"
echo "  • Created Python virtual environment"
echo "  • Installed Flask, Bokeh, and other dependencies"
echo "  • Generated sample CSV data"
# echo "  • Configured Git with your name and email"
# echo "  • Created your feature branch: $feature_branch"
echo ""
echo "🚀 You're ready to start! Try these commands:"
echo "  python app.py                    # Start the Flask app"
echo "  git status                       # Check your Git status"
echo "  git branch                       # See all branches"
echo ""
echo "📖 Open TRAINING.md for your tasks and Git command reference!"

# Test the app briefly
echo ""
echo "🧪 Testing the Flask app..."
python -c "
import sys
try:
    from app import create_app
    app = create_app()
    print('✅ Flask app can be imported successfully')
except Exception as e:
    print(f'❌ Error testing Flask app: {e}')
    sys.exit(1)
"

echo ""
echo "🎯 Ready to begin training! Good luck!"