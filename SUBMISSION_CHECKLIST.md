# Checklist: screenshots for submission

Take one screenshot per item when publishing to GitHub.

| # | What to capture | How to get it |
|---|-----------------|---------------|
| 1 | Project structure | Explorer: `cursor-github-mvp/`, `src/`, `README.md` |
| 2 | MVP runs | Terminal: `python src/app.py km 10` and `python src/app.py km -5` |
| 3 | First local commit | Cursor Source Control or `git log --oneline` showing `init project` |
| 4 | GitHub repo + main | Browser: github.com/.../cursor-github-mvp, branch `main` |
| 5 | Feature branch | GitHub branch dropdown: `feature/add-input-validation` |
| 6 | Open Pull Request | GitHub PR page with title and description |
| 7 | Merged PR | GitHub PR status: merged; `main` contains validation code |
| 8 | README | Open README on GitHub or locally with run instructions and Git steps |

## Archive

Zip the project folder (without `.git` if file size matters; with `.git` if history is required):

```powershell
Compress-Archive -Path e:\docker\cursor-github-mvp -DestinationPath e:\docker\cursor-github-mvp.zip -Force
```
