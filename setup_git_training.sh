#!/bin/bash

# Git Training Setup Script
# Run this script to prepare the repository for training

echo "🚀 Setting up Git Training Repository..."

# Initialize git repository if not already done
if [ ! -d ".git" ]; then
    echo "📝 Initializing Git repository..."
    git init
    git add .
    git commit -m "Initial commit: Flask metrics training app"
else
    echo "✅ Git repository already initialized"
fi

# Create .gitignore if it doesn't exist
if [ ! -f ".gitignore" ]; then
    echo "📄 Creating .gitignore..."
    cat > .gitignore << 'EOF'
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual Environment
venv/
env/
ENV/

# IDEs
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Logs
*.log

# Local data (keep training data)
data/local_*.csv
instance/
EOF
fi

# Create sample branches structure
echo "🌿 Creating sample branch structure..."
current_branch=$(git branch --show-current)

# Create and setup main branch
git checkout -b main 2>/dev/null || git checkout main
git add .
git commit -m "Setup: Complete training environment" 2>/dev/null || echo "No changes to commit"

# Create example feature branches for demo
branches=(
    "feature/alice-dashboard-improvements"
    "feature/bob-new-metrics"
    "feature/charlie-chart-styling"
    "feature/diana-data-enhancements"
)

for branch in "${branches[@]}"; do
    git checkout -b "$branch" main 2>/dev/null || git checkout "$branch"
    git checkout main
done

# Return to original branch or main
git checkout "$current_branch" 2>/dev/null || git checkout main

echo "✅ Git training repository setup complete!"
echo ""
echo "📋 Setup Summary:"
echo "  • Git repository initialized"
echo "  • .gitignore created"  
echo "  • Main branch established"
echo "  • Example feature branches created"
echo ""
echo "🎯 Next Steps:"
echo "  1. Push to remote repository: git remote add origin <repo-url>"
echo "  2. Push main branch: git push -u origin main"
echo "  3. Share repository URL with training participants"
echo ""
echo "📚 Training participants should start with:"
echo "  git clone <repo-url>"
echo "  cd flask_metrics_app"
echo "  source setup_user_env.sh"