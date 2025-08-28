@echo off
echo ========================================
echo 311 Efficient File - GitHub Upload Helper
echo ========================================
echo.

echo This script will help you upload your project to GitHub.
echo Make sure you have Git installed and configured.
echo.

echo Step 1: Initialize Git repository
git init

echo.
echo Step 2: Add all files (excluding those in .gitignore)
git add .

echo.
echo Step 3: Create initial commit
git commit -m "Initial commit: 311 Hurricane Beryl Analysis Project"

echo.
echo Step 4: Add remote repository
git remote add origin https://github.com/macster34/311_Efficeint_File.git

echo.
echo Step 5: Push to GitHub
git branch -M main
git push -u origin main

echo.
echo ========================================
echo Upload complete!
echo ========================================
echo.
echo Your repository is now available at:
echo https://github.com/macster34/311_Efficeint_File.git
echo.
pause
