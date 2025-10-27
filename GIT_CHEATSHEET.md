# Git Workshop Cheat Sheet

## Essential Git Commands for Training

### Getting Started
```bash
# Clone repository
git clone <repository-url>
cd flask_metrics_app

# Check current status
git status

# See which branch you're on
git branch

# See all branches (local and remote)
git branch -a
```

### Working with Branches
```bash
# Create and switch to new branch
git checkout -b feature/your-name-improvements

# Switch to existing branch  
git checkout branch-name

# Switch back to main
git checkout main

# Delete a branch (after merging)
git branch -d feature/branch-name
```

### Making Changes
```bash
# See what changed
git diff

# See what changed in a specific file
git diff filename.py

# Stage specific files
git add filename.py

# Stage all changes
git add .

# Unstage files
git reset filename.py
```

### Committing Changes
```bash
# Commit staged changes
git commit -m "Your descriptive commit message"

# Stage and commit in one command
git commit -am "Quick commit message"

# Amend the last commit message
git commit --amend -m "New commit message"
```

### Viewing History
```bash
# See commit history
git log

# See commit history (one line per commit)
git log --oneline

# See last 5 commits
git log --oneline -5

# See commits with file changes
git log --stat
```

### Working with Remote Repository
```bash
# See remote repositories
git remote -v

# Push your branch to remote
git push origin feature/your-name-improvements

# Push and set upstream tracking
git push -u origin feature/your-name-improvements

# Pull latest changes from remote
git pull origin main
```

### Useful Shortcuts
```bash
# Quick status check
git status -s

# See the last commit
git show

# See changes in the last commit
git show --stat

# Undo last commit (keep changes in working directory)
git reset --soft HEAD~1

# Completely undo last commit (lose changes)
git reset --hard HEAD~1
```

## Common Training Scenarios

### Scenario 1: First Time Setup
```bash
git clone <repo-url>
cd flask_metrics_app  
source setup_user_env.sh
git checkout -b feature/yourname-improvements
```

### Scenario 2: Making Your First Commit
```bash
# Edit templates/index.html with your name
git status                                    # See what changed
git diff templates/index.html                # Review your changes
git add templates/index.html                 # Stage the file
git commit -m "Add personal touch to jmendoza homepage"   # Commit
git push origin feature/yourname-improvements    # Push to remote
```

### Scenario 3: Multiple File Changes
```bash
# Edit multiple files
git status                          # See all changed files
git add endpoints/metrics.py        # Stage first file
git commit -m "Add summary endpoint"    # Commit first change
git add endpoints/charts.py         # Stage second file  
git commit -m "Customize chart colors"  # Commit second change
git push origin feature/yourname-improvements
```

### Scenario 4: Checking Your Work
```bash
git log --oneline                   # See your commit history
git show                           # See details of last commit
git diff HEAD~1                    # Compare with previous commit
```

## Troubleshooting

### "Nothing to commit"
- You haven't made any changes, or
- You forgot to `git add` your files

### "Please commit your changes first"
- You have uncommitted changes
- Either commit them or use `git stash` to save them temporarily

### "Branch already exists" 
- Use `git checkout existing-branch-name` instead of `git checkout -b`

### "Permission denied" when pushing
- Check if you have write access to the repository
- Make sure you're pushing to the correct remote URL

### "Your branch is behind origin/main"
- Pull the latest changes: `git pull origin main`
- Then you can continue working

## Best Practices for This Workshop

1. **Commit early and often** - Make small, focused commits
2. **Write descriptive commit messages** - Explain what and why, not just what
3. **Use your feature branch** - Don't work directly on main
4. **Test before committing** - Make sure your code works
5. **Review before pushing** - Use `git diff` and `git status`

## Workshop Success Checklist
- [ ] Successfully created and switched to your feature branch
- [ ] Made at least 3 meaningful commits
- [ ] Pushed your branch to the remote repository  
- [ ] Used `git status`, `git diff`, and `git log` commands
- [ ] Can explain the difference between working directory, staging area, and repository