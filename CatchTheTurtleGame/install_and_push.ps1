<#
PowerShell helper to:
- Check for Git; if missing, attempt to install via winget
- Initialize a local git repo, make initial commit
- Create a GitHub repo using `gh` if available, otherwise ask for remote URL
- Push to `origin/main`

Run this script from the project root (same folder as this file):
    powershell -ExecutionPolicy Bypass -File .\install_and_push.ps1

Review the script before running. It may require admin rights for installing Git.
#>

function Check-Command($cmd){
    $proc = Get-Command $cmd -ErrorAction SilentlyContinue
    return $null -ne $proc
}

Write-Host "Checking for Git..."
if (-not (Check-Command git)){
    Write-Host "Git not found." -ForegroundColor Yellow
    if (Check-Command winget){
        $ok = Read-Host "Install Git via winget now? (y/N)"
        if ($ok -match '^[yY]'){
            Write-Host "Installing Git via winget..." -ForegroundColor Cyan
            winget install --id Git.Git -e --source winget
        } else {
            Write-Host "Please install Git manually and re-run this script." -ForegroundColor Red
            exit 1
        }
    } else {
        Write-Host "winget not available. Please install Git: https://git-scm.com/downloads" -ForegroundColor Red
        exit 1
    }
}

Write-Host "Initializing local git repository..."
if (-not (Test-Path ".git")){
    git init
} else {
    Write-Host ".git already exists — skipping git init." -ForegroundColor Yellow
}

git add .
git commit -m "Initial commit" --allow-empty || Write-Host "No changes to commit or commit failed." -ForegroundColor Yellow

if (Check-Command gh){
    Write-Host "GitHub CLI (gh) found. Creating repository using gh..."
    $repo = Read-Host "Enter repo name to create on GitHub (username/repo or just repo)"
    if ($repo -ne ""){
        gh auth status 2>$null
        gh repo create $repo --public --source=. --remote=origin --push
        Write-Host "Created and pushed to GitHub repo: $repo"
        exit 0
    }
}

$remote = Read-Host "Enter remote URL (e.g. https://github.com/USERNAME/REPO.git) or leave empty to skip"
if ($remote -ne ""){
    git branch -M main
    git remote add origin $remote -ErrorAction SilentlyContinue
    git push -u origin main
    Write-Host "Pushed to $remote"
} else {
    Write-Host "Remote not provided — local repo initialized. You can add a remote later and push." -ForegroundColor Yellow
}

Write-Host "Done. Verify on GitHub or run 'git status' locally." -ForegroundColor Green
