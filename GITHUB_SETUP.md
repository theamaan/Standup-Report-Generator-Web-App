# GitHub Setup Instructions

Follow these steps to push the project to GitHub:

## Step 1: Navigate to Project Directory
```bash
cd "\\molina.mhc\mhroot\CorpIS\OM\Abhirup Roy\Project"
```

## Step 2: Initialize Git Repository
```bash
git init
```

## Step 3: Configure Git User (First time only)
```bash
git config user.name "Your Name"
git config user.email "your.email@example.com"
```

Or globally:
```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

## Step 4: Add All Files
```bash
git add .
```

## Step 5: Create Initial Commit
```bash
git commit -m "Initial commit: Daily Standup Report Generator Web App

- Flask backend with Cerebras API integration
- Responsive frontend with HTML/CSS/JavaScript
- Transcript processing and report generation
- Sample transcript and comprehensive documentation"
```

## Step 6: Add Remote Repository
```bash
git remote add origin https://github.com/theamaan/Standup-Report-Generator-Web-App.git
```

## Step 7: Rename Branch to main (if needed)
```bash
git branch -M main
```

## Step 8: Push to GitHub
```bash
git push -u origin main
```

## Note:
You may be prompted to authenticate with GitHub. You can use:
- Personal Access Token (recommended for HTTPS)
- SSH key (more secure)
- GitHub CLI authentication

## Verify Upload
Visit: https://github.com/theamaan/Standup-Report-Generator-Web-App
to verify all files are uploaded.

## Troubleshooting

### If you get "fatal: not a git repository"
Make sure you ran `git init` first.

### If you get authentication errors
- For HTTPS: Use a Personal Access Token instead of your password
- For SSH: Make sure your SSH key is configured with GitHub

### If you get "remote origin already exists"
Run: `git remote remove origin` then add it again

### If files are missing after push
Ensure you ran `git add .` and `git commit` before pushing
