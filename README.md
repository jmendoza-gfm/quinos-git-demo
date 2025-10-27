# Flask Metrics App - Git Training Repository

A hands-on Flask webapp designed for teaching Git fundamentals to data teams. Features interactive Bokeh visualizations and CSV-based data storage for easy collaboration practice.

## 🎯 Training Objectives
- Learn essential Git commands through practical application
- Practice branching and merging workflows
- Understand staging, committing, and pushing changes
- Experience collaborative development scenarios
- Build confidence with version control in data projects

## Prerequisites
- VS Code installed on computer
- GitHub account + access to [this repo]()
- Basic knowledge of Python + Markdown
- Basic knowledge of the Command-line Interface (CLI)

## 🚀 Quick Start for Participants

### For Training Participants:
```bash
# Clone the repository
git clone <repository-url>
cd flask_metrics_app

# Run the setup script (handles environment + Git config)
./setup_user_env.sh

# Start coding and learning Git!
# Follow instructions in TRAINING.md
```

### For Instructors:
```bash
# Setup the training repository
./setup_git_training.sh

# Push to remote repository
git remote add origin <your-repo-url>
git push -u origin main

# Share repo URL with participants
````

## Project Structure
```bash
├── app.py                # Main Flask application
├── endpoints/            # Organized endpoint modules
│   ├── __init__.py
│   ├── health.py         # Health check endpoints
│   ├── metrics.py        # Metrics API endpoints
│   └── charts.py         # Chart visualization endpoints
├── data/
│   └── metrics.csv       # Static data source
├── templates/
│   ├── base.html         # Base template
│   ├── index.html        # Home page
│   └── chart.html        # Charts page
├── tests/
│   └── test_app.py
├── generate_data.py      # Utility to generate sample CSV data
└── requirements.txt
```

## API Endpoints
- GET `/` - Home dashboard
- GET `/chart` - Interactive Bokeh charts
- GET `/health` - Health check
- GET `/api/metrics` - Raw metrics data (JSON)
- GET `/api/chart-data` - Chart visualization data (Bokeh format)

## Testing
```python
pytest -v
```

## Data Management
The app uses CSV files instead of a database for simplicity:

- Modify data/metrics.csv to change the displayed data
- Run python generate_data.py to create new sample data
- No database setup or migrations required
