# Instructor Setup Guide

## Pre-Workshop Setup (Instructor)

### 1. Repository Preparation
```bash
# Run the setup script
./setup_git_training.sh

# Create a remote repository (GitHub/GitLab)
git remote add origin <your-repo-url>
git push -u origin main

# Share the repository URL with participants
```

### 2. Participant Instructions
Send participants this setup command sequence:
```bash
git clone <repository-url>
cd flask_metrics_app
./setup_user_env.sh
```

## Workshop Flow (90 minutes)

### Introduction (15 minutes)
1. **Git Basics Overview** (5 min)
   - Version control concepts
   - Working directory vs staging vs repository
   - Branching model

2. **Environment Setup** (10 min)
   - Participants run `./setup_user_env.sh`
   - Verify everyone can start the Flask app
   - Quick demo of the metrics dashboard

### Hands-On Tasks (60 minutes)

#### Task 1: First Git Workflow (15 min)
**Objective:** Learn basic Git commands
- Edit `templates/index.html` with personal information
- Practice: `git status`, `git diff`, `git add`, `git commit`
- Push to their feature branch

#### Task 2: Multiple Commits (15 min)  
**Objective:** Atomic commits and commit messages
- Add new endpoint in `endpoints/metrics.py`
- Practice staging and committing individual files
- Learn descriptive commit messages

#### Task 3: Working with History (15 min)
**Objective:** Navigation and inspection
- Customize chart styling in `endpoints/charts.py`
- Use `git log`, `git show` to inspect changes
- Practice `git diff` between commits

#### Task 4: Collaboration Scenario (15 min)
**Objective:** Understanding branches and merges
- Edit `templates/base.html` (footer section)
- Create intentional "conflicts" for learning
- Demonstrate merge conflict resolution

### Wrap-up and Q&A (15 minutes)
- Review common Git workflows
- Discuss branching strategies
- Next steps for advanced Git usage

## Monitoring Participant Progress

### Check Individual Progress
```bash
# See all remote branches (participant branches)
git branch -r

# Check a specific participant's commits
git log origin/feature/participant-name-personal-endpoint --oneline
```

### Common Issues and Solutions

**Issue**: "I can't see my changes in the app"
**Solution**: Make sure they're editing the correct files and restarting Flask

**Issue**: "Git says I have no changes to commit"  
**Solution**: Check they saved their files and are in the right directory

**Issue**: "I'm getting merge conflicts"
**Solution**: Perfect! Use this as a teaching moment for conflict resolution

**Issue**: "I accidentally committed to main branch"
**Solution**: Teach them to create a feature branch and cherry-pick commits

## Assessment Criteria

### Beginner Level Success
- [ ] Can create and switch to feature branch
- [ ] Can stage and commit changes
- [ ] Can push to remote repository
- [ ] Understands `git status` and `git diff`

### Intermediate Level Success  
- [ ] Makes atomic, well-described commits
- [ ] Can navigate commit history with `git log`
- [ ] Understands staging area concept
- [ ] Can resolve simple merge conflicts

### Advanced Level Success
- [ ] Comfortable with branching workflows
- [ ] Can inspect and compare commits
- [ ] Understands remote repository concepts
- [ ] Ready for team collaboration workflows

## Post-Workshop Resources

### Participants should continue learning:
1. **Advanced Git**: rebasing, cherry-picking, bisect
2. **Collaboration**: Pull requests, code reviews
3. **Workflows**: GitFlow, GitHub Flow
4. **Tools**: GUI clients, IDE integration

### Recommended Next Steps:
1. Set up a team repository for real projects
2. Implement pull request workflows
3. Practice with merge conflicts in safe environment
4. Learn Git hooks for automation

## Files Modified During Workshop

Participants will typically modify:
- `templates/your_username.html` - Personal homepage customization
- `endpoints/metrics.py` - New API endpoints
- `endpoints/charts.py` - Chart styling
- `generate_data.py` - Custom data patterns  
- `templates/base.html` - Footer (merge conflict practice)

Each participant's branch will have 3-5 commits showcasing different Git workflows.