@echo off
echo ========================================
echo Deploy Student Pass Predictor to GitHub
echo ========================================
echo.

echo This script will help you push your app to GitHub for deployment.
echo.
echo Prerequisites:
echo 1. You need a GitHub account
echo 2. Git should be installed on your computer
echo.

pause

echo Step 1: Initializing Git repository...
git init

echo Step 2: Adding all files...
git add .

echo Step 3: Creating initial commit...
git commit -m "Initial commit: Student Pass Predictor ML App"

echo.
echo ========================================
echo NEXT STEPS (Manual):
echo ========================================
echo.
echo 1. Go to GitHub.com and create a new repository
echo 2. Name it: student-pass-predictor
echo 3. Copy the repository URL
echo 4. Run these commands with YOUR repository URL:
echo.
echo    git remote add origin https://github.com/YOUR_USERNAME/student-pass-predictor.git
echo    git branch -M main
echo    git push -u origin main
echo.
echo 5. Then go to share.streamlit.io to deploy!
echo.
echo ========================================

pause