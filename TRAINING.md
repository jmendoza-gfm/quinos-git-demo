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

### 1. Clone the Repository (CLI)
```bash
git clone <repository-url>
cd quinos-git-demo
```

### 2. Set Up Your Environment (unless you've run `setup_user_env.sh`)
- Use the automated script (CLI):
    ```bash
    ./setup_user_env.sh
    ```
- Or manually set up (CLI):
    ```bash
    # Create virtual environment
    python -m venv venv
    source venv/bin/activate    # activate it

    # Install dependencies
    pip install -r requirements.txt

    # Generate sample data
    python generate_data.py

    # Copy practice files for training tasks
    cp endpoints/task1.py endpoints/your_username.py
    cp templates/task1.html templates/your_username.html

    # Test the app
    python app.py
    # Visit http://localhost:5000
    ```

### 3. Create Your Feature Branch (CLI)
```bash
# In the terminal, run the following to create and switch to your feature branch
git checkout -b feature/your-username-personal-endpoint
# Example: git checkout -b feature/joaquin-mendoza-personal-endpoint
```

## Training Tasks

### Task 0: Add a Personal Endpoint (Beginner)
1. Rename `endpoints/your_username.py` + `templates/your_username.html` (CLI or VS Code File Explorer):
    - In VS Code File Explorer, rename the file directly by right-clicking and selecting "Rename"

    - Or via CLI:
        ```bash
        # Example commands to run in terminal (replace 'jmendoza' with your actual username):
        mv endpoints/your_username.py endpoints/jmendoza.py
        mv templates/your_username.html templates/jmendoza.html
        ```

2. Update code in `endpoints/<your_username>.py` (Python):
    ```python
    # In endpoints/<your_username>.py, update the route to your username

    # TODO: Replace 'your_username' with your actual username (e.g. 'jmendoza')
    bp = Blueprint('your_username', __name__)

    # TODO: Replace 'your_username' with your actual username (e.g. '/jmendoza')
    @bp.route('/your_username')
    def index():
        # TODO: Replace 'your_username' with your username (e.g. 'jmendoza.html')
        return render_template('your_username.html')
    ```

    Updated example:

    ```python
    bp = Blueprint('jmendoza', __name__)

    @bp.route('/jmendoza')
    def index():
        return render_template('jmendoza.html')
    ```

3. Update code in `templates/base.html` (Python):
    ```html
    # In base.html, find the navigation section and replace 'your_username' with your actual username

    <!-- TODO: Replace 'your_username' with your actual username -->
    <a href="/your_username">your_username</a>
    ```

    Updated example:
    ```html
    <a href="/jmendoza">jmendoza</a>
    ```

4. Test your changes by running the app and visiting your new endpoint (CLI):
    ```bash
    # In the terminal, run:
    python app.py

    # Visit http://localhost:5000/jmendoza (replace 'jmendoza' with your actual username)

    # Stop the app by pressing Ctrl + C while your cursor is in the terminal
    ```

### Task 1: Personalize the Dashboard (Beginner)
1. Update code in `templates/<your_username>.html` to add personal touches (Python):
    ```html
    <!-- In templates/<your_username>.html, add your name and a personal message -->
    <h1>📊 [Your Username]'s Metrics Dashboard</h1>
    <p>Welcome to the simplified Flask metrics application!</p>

    <!-- TODO: Add your personal message here -->
    <div style="background: #e3f2fd; padding: 15px; border-radius: 8px; margin: 20px 0;">
        <h3>💭 Personal Message:</h3>
        <p><em>"[Add your favorite quote or message about data/learning here]"</em></p>
        <p>- [Your Username], Data Team Training Workshop</p>
    </div>
    ```

    Updated example for `templates/jmendoza.html`:
    ```html
    <h1>📊 JMendoza's Metrics Dashboard</h1>
    <p>Welcome to the simplified Flask metrics application!</p>

    <div style="background: #e3f2fd; padding: 15px; border-radius: 8px; margin: 20px 0;">
        <h3>💭 Personal Message:</h3>
        <p><em>"Git CLI >>> GitHub Desktop"</em></p>
        <p>- JMendoza, DesSci Team Training Workshop</p>
    </div>
    ```

2. Commit your changes with a descriptive message (CLI):
    ```bash
    # Stage all changes and commit
    git add .

    # Replace <your_username> with your actual username
    git commit -m "Add personal touch to <your_username> dashboard homepage"
    ```

    Updated example:
    ```bash
    git add .
    git commit -m "Add personal touch to jmendoza dashboard homepage"
    ```

3. Push your branch to the remote repository (CLI):  
    ```bash
    # Replace <your-username> with your actual username
    git push origin feature/your-username-personal-endpoint
    ```

    Updated example:
    ```bash
    git push origin feature/jmendoza-personal-endpoint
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
git push origin feature/your-name-personal-endpoint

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