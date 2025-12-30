@echo off
REM ============================================
REM GitHub Repo Create & Push Script
REM ============================================

echo.
echo GitHub Repository Creation
echo ===========================
echo.

REM Check for token
set /p TOKEN="Enter GitHub Personal Access Token: "

if "%TOKEN%"=="" (
    echo.
    echo No token provided.
    echo.
    echo To create a token:
    echo 1. Go to https://github.com/settings/tokens
    echo 2. Click "Generate new token (classic)"
    echo 3. Select "repo" scope
    echo 4. Copy the token and paste above
    echo.
    pause
    exit /b 1
)

echo.
echo Creating repository...
curl -s -X POST "https://api.github.com/user/repos" ^
  -H "Authorization: token %TOKEN%" ^
  -d "{\"name\":\"todo-app\",\"description\":\"Full-featured todo app with CLI and Web UI - FastAPI + Python\",\"private\":false}"

echo.
echo.
echo Pushing code to GitHub...
echo ===========================
git push -u origin master

echo.
echo ===========================
echo SUCCESS! Repository created and code pushed.
echo.
echo NEXT: Deploy to Railway
echo 1. Go to https://railway.app/dashboard
echo 2. Click "New Project"
echo 3. Select "Deploy from GitHub"
echo 4. Choose "todo-app"
echo 5. Click "Deploy"
echo.
echo Your app will be available at:
echo https://todo-app.up.railway.app
echo ===========================

pause
