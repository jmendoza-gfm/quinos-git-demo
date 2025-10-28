# Flask Metrics App - Git Training Repository

A hands-on Flask web app designed for teaching Git fundamentals to DesSci + AE. Features interactive Bokeh visualizations and CSV-based data storage for easy collaboration practice.

## 🎯 Training Objectives
- Learn essential Git CLI commands through practical application
- Practice branching and merging workflows
- Understand staging, committing, and pushing changes
- Experience collaborative development scenarios
- Build confidence with version control in data projects

## Prerequisites
- VS Code installed on computer
- GitHub account + access to [this repo](https://github.com/jmendoza-gfm/quinos-git-demo)
- Basic knowledge of Python + Markdown
- Basic knowledge of the Command-line Interface (CLI)
- Git installed locally (see [Git installation guide](https://git-scm.com/book/en/v2/Getting-Started-Installing-Git#:~:text=download/linux.-,Installing%20on%20macOS,-There%20are%20several))

## 🚀 Quick Start for Participants

### For Training Participants:
```bash
# Execute these commands in your terminal
# Open the terminal (Ctrl + `) or (View > Terminal) in VS Code
# ======================================================

# 1) Clone the repository
git clone <repository-url>
cd flask_metrics_app

# 2) Run the setup script (handles environment + dependencies)
./setup_user_env.sh

# Important!! You should see the prefix (venv) in your terminal indicating the virtual environment is active
# If not, activate it manually:
source venv/bin/activate

# 3) Set up your git config (for signing commits)
git config user.name "YOUR FULL NAME"
git config user.email "YOUR.EMAIL@gofundme.com"

# 4) Create and switch to your feature branch (replace 'your-username' with your email prefix)
git checkout -b feature/your-username-personal-endpoint
# Example: git checkout -b feature/jmendoza-personal-endpoint

# 5) Start coding and learning Git!
# Follow instructions in TRAINING.md starting from "## Training Tasks"
```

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
- GET `/your_username` - Personalized endpoint (to be created by you!)

## Testing
```python
pytest -v
```

## Data Management
The app uses CSV files instead of a database for simplicity:

- Modify `data/metrics.csv` to change the displayed data
- Run `python generate_data.py` to create new sample data
- No database setup or migrations required
