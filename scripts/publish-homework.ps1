#Requires -Version 5.1
$ErrorActionPreference = "Stop"

$RepoRoot = Split-Path -Parent $PSScriptRoot
Set-Location $RepoRoot

function Require-GhAuth {
    $null = gh auth status 2>&1
    if ($LASTEXITCODE -ne 0) {
        Write-Host "Run: gh auth login" -ForegroundColor Yellow
        exit 1
    }
}

Require-GhAuth

$repoName = "cursor-github-mvp"

Write-Host "==> Pushing main..."
git checkout main
if (-not (git remote get-url origin 2>$null)) {
    gh repo create $repoName --public --source=. --remote=origin --push
} else {
    git push -u origin main
}

Write-Host "==> Pushing feature branch..."
git push -u origin feature/add-input-validation

Write-Host "==> Creating Pull Request..."
$prUrl = gh pr create --base main --head feature/add-input-validation `
    --title "Add input validation and version flag" `
    --body-file PR_DESCRIPTION.md

Write-Host "PR created: $prUrl"

Write-Host "==> Merging Pull Request..."
gh pr merge --merge --delete-branch

Write-Host "==> Syncing local main..."
git checkout main
git pull origin main

Write-Host "Done. Repository is ready for screenshots and submission."
