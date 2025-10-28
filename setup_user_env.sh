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
# echo "📊 Generating sample data..."
# python generate_data.py

# Copy practice files for training tasks
echo "📝 Setting up practice files for training tasks..."
cp endpoints/task0.py endpoints/your_username.py
cp templates/task1.html templates/your_username.html

echo ""
echo "✅ Setup complete! Here's what we've done:"
echo "  • 🐍 Created Python virtual environment"
echo "  • 📦 Installed Flask, Bokeh, and other dependencies"
echo "  • 📊 Generated sample CSV data"
echo "  • 📝 Created practice files for your training tasks"
echo ""
echo "🚀 You're ready to start! Try these commands:"
echo "  python app.py                    # Start the Flask app (will only work after Task 0)"
echo "  git status                       # Check your Git status"
echo "  git branch -a                    # See all branches"
echo ""
echo "📖 Open TRAINING.md and start at 'Training Tasks'!"

echo ""
echo "🎯 Ready to begin training! Good luck!"