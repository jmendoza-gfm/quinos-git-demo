# Git Training Workshop - Flask Metrics App

## Overview
Welcome to the Git training workshop! You'll be working with a Flask metrics dashboard to learn Git basics through hands-on practice.

## Workshop Structure
Each participant will:
1. Clone this repository
2. Create their own feature branch
3. Make specific changes to the codebase
4. Commit and push their changes
5. Create a pull request (optional)

## Getting Started

### 1. Clone the Repository
```bash
git clone <repository-url>
cd quinos-git-demo
```

### 2. Set Up Your Environment (unless you've run `setup_user_env.sh`)
- Use the automated script:
    ```bash
    ./setup_user_env.sh
    ```
- Or manually set up:
    ```bash
    # Create virtual environment
    python -m venv venv
    source venv/bin/activate    # activate it

    # Install dependencies
    pip install -r requirements.txt

    # Generate sample data
    python generate_data.py

    # Test the app
    python app.py
    # Visit http://localhost:5000
    ```

### 3. Create Your Feature Branch
```bash
# Create and switch to your feature branch
git checkout -b feature/your-name-improvements
# Example: git checkout -b feature/joaquin-mendoza-improvements
```

## Training Tasks

### Task 0: Add a Personal Endpoint (Beginner)
- Change filename for `endpoints/[your_first_name].py`
- Update `endpoints/[your_first_name].py` with your first name
    ```python
    @bp.route('/your_first_name')

    # updated
    @bp.route('/quino')
    ```
- Update `templates/base.html` with your first name
    ```python
    <a href="/your_first_name">[your_first_name]</a>

    # updated
    <a href="/quino">quino</a>
    ```

### Task 1: Personalize the Dashboard (Beginner)
- Copy the template file and rename it using your name:
    ```bash
    cp templates/task1_beginner_homepage_template.html templates/<yourname>_homepage.html

    # Example:
    cp templates/task1_beginner_homepage_template.html templates/joaquin_mendoza_homepage.html
    ```
- Edit the copied file `templates/<yourname>_homepage.html` to add personal touches:
    - Add your name to the dashboard title
    - Add a personal message or quote
- Commit your changes with a descriptive message
    ```bash
    git add templates/<yourname>_homepage.html
    git commit -m "Add personal touch to personal dashboard homepage"
    ```

### Task 2: Add a New Metric Endpoint (Intermediate)
**File to edit:** `task2_intermediate_metrics_code.py`
- Add a new API endpoint `/api/metrics/summary` that returns basic stats
- Include: count, average, min, max of the metrics data
- Move `task2_intermediate_metrics_code.py` to `endpoints/metrics_summary.py`
    ```bash
    mv task2_intermediate_metrics_code.py endpoints/metrics_summary.py
    ```

- Test your endpoint works
    ```bash
    git add endpoints/metrics_summary.py
    git commit -m "Add metrics summary endpoint with basic statistics"
    ```

### Task 3: Customize Chart Styling (Intermediate)
**File to edit:** `endpoints/charts.py`
- Change the chart colors (line and circle colors)
- Modify the chart title to include your name
- Adjust chart dimensions if desired
    ```bash
    git add endpoints/charts.py
    git commit -m "Customize chart appearance with personal styling"
    ```

### Task 4: Add New Sample Data (Advanced)
**File to edit:** `generate_data.py`
- Create a new function `generate_personal_data()` 
- Add different metric patterns (seasonal, trending, random)
- Generate data with your initials as the metric name
    ```bash
    git add generate_data.py data/
    git commit -m "Add personalized data generation with custom patterns"
    ```

### Task 5: Add a Footer Component (Collaboration Practice)
**File to edit:** `templates/base.html`
- Add a footer with your name and training date
- Style it with CSS
- This task will create merge conflicts intentionally for learning
    ```bash
    git add templates/base.html
    git commit -m "Add personal footer to base template"
    ```

## Git Commands Reference
```bash
# Check status
git status

# See what changed
git diff

# Stage specific files
git add filename.py

# Stage all changes
git add .

# Commit with message
git commit -m "Your descriptive message"

# Push your branch
git push origin feature/your-name-improvements

# Switch branches
git checkout branch-name

# See all branches
git branch -a

# See commit history
git log --oneline

# Check current branch
git branch
```

## Common Scenarios You'll Practice

### Scenario 1: First Commit
1. Make changes to `templates/index.html`
2. Stage and commit your changes
3. Push to your feature branch

### Scenario 2: Multiple Commits
1. Make changes to multiple files
2. Commit them separately with different messages
3. Practice atomic commits (one logical change per commit)

### Scenario 3: Checking Your Work
1. Use `git status` to see what's changed
2. Use `git diff` to review changes before committing
3. Use `git log` to see your commit history

### Scenario 4: Fixing Mistakes
1. Make a typo in a commit message
2. Learn to amend commits
3. Practice unstaging files

## Workshop Completion Checklist
- [ ] Successfully cloned the repository
- [ ] Created your personal feature branch
- [ ] Completed at least tasks 0-1 with proper commits
- [ ] Pushed your branch to the remote repository
- [ ] Can navigate the commit history
- [ ] Understand the difference between working directory, staging, and repository

## Troubleshooting
- **App won't start**: Make sure you've activated your virtual environment and installed dependencies
- **Import errors**: Run `pip install -r requirements.txt`
- **No data showing**: Run `python generate_data.py` to create sample data
- **Git conflicts**: Ask your instructor for help with merge conflicts

## Next Steps
After completing this workshop:
1. Practice branching strategies (feature branches, main branch)
2. Learn about pull requests and code reviews
3. Explore advanced Git commands (rebase, cherry-pick, etc.)
4. Study GitFlow or GitHub Flow workflows