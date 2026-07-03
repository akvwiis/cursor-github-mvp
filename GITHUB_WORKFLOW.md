# Publish homework to GitHub

Run these steps after `gh auth login` (one-time).

Replace `YOUR_GITHUB_USERNAME` with your GitHub login.

## 1. Create remote repository and push main

```powershell
cd e:\docker\cursor-github-mvp

git checkout main
gh repo create cursor-github-mvp --public --source=. --remote=origin --push
```

If the repo already exists:

```powershell
git remote add origin https://github.com/YOUR_GITHUB_USERNAME/cursor-github-mvp.git
git push -u origin main
```

## 2. Push feature branch

```powershell
git push -u origin feature/add-input-validation
```

## 3. Create Pull Request

```powershell
gh pr create --base main --head feature/add-input-validation `
  --title "Add input validation and version flag" `
  --body "Adds validators.py for km/celsius checks, --version flag, and clearer error messages."
```

## 4. Merge via GitHub

```powershell
gh pr merge --merge
```

Or open the PR URL in the browser and click **Merge pull request** → **Confirm merge**.

## 5. Sync local main

```powershell
git checkout main
git pull origin main
```

## Suggested PR description

**Title:** Add input validation and version flag

**Body:**
- Added `src/validators.py` with checks for negative km and below-absolute-zero Celsius
- Added `--version` flag to CLI
- Updated README with validation behavior
