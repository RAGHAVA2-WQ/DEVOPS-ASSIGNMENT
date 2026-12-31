# Git Workflow Guide (Solo Developer Adaptation)

The supplied lab procedure expects two students with separate accounts, feature branches, reviews and an actual merge conflict. This guide maps the project to that workflow without claiming that one person is two contributors.

## Suggested commands

```bash
git init
git branch -M main
git add .
git commit -m "chore: create expense tracker project structure"

git checkout -b feature/expense-management
# Implement/review src/expense_manager.py and tests
git add src/expense_manager.py tests/
git commit -m "feat: implement expense recording and history"
git commit -am "test: cover expense validation and monthly filtering"

git checkout main
git checkout -b feature/category-budget-management
# Implement/review src/budget_manager.py
git add src/budget_manager.py
git commit -m "feat: add category and monthly budget management"

git checkout main
git merge feature/expense-management
git merge feature/category-budget-management
```

## Pull requests and reviews
Push feature branches and open pull requests in GitHub if your instructor accepts solo PRs. A self-authored PR is not a peer review. A genuine review requires another authorized GitHub user.

## Real merge conflict demonstration
To meet the assignment's conflict requirement, create two branches from the same `main` commit and edit the same paragraph in `TASKS.md` differently. Commit both changes, merge one branch, then merge the updated `main` into the other branch. Resolve the conflict by retaining both changes, remove conflict markers, commit the resolution and push. Do not type conflict markers manually and present them as a real conflict.

## Evidence checklist
Capture actual screenshots of:
- Repository and file structure
- Issues and branches
- Commit history
- Pull requests and genuine review (if available)
- Conflict shown by Git and its resolution
- Successful application run and unit tests
