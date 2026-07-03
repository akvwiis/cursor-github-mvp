# Publish homework to GitHub (one script)

Prerequisites: [GitHub CLI](https://cli.github.com/) installed, then run once:

```powershell
gh auth login
```

Run from project root:

```powershell
cd e:\docker\cursor-github-mvp
.\scripts\publish-homework.ps1
```

The script will:

1. Push `main` (create repo on GitHub if needed)
2. Push `feature/add-input-validation`
3. Open a Pull Request into `main`
4. Merge the PR via GitHub

See also [GITHUB_WORKFLOW.md](GITHUB_WORKFLOW.md) for manual steps.
