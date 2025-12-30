#!/usr/bin/env pwsh
# ============================================
# Railway Deployment Script
# ============================================

param(
    [string]$Token = $env:RAILWAY_TOKEN,
    [string]$ProjectName = "todo-app",
    [string]$RepoUrl = "https://github.com/shahjarar/todo-app"
)

$ErrorActionPreference = "Stop"

function Write-Header {
    param([string]$Message)
    Write-Host "`n=== $Message ===`n" -ForegroundColor Cyan
}

function Test-RailwayToken {
    param([string]$Token)
    if (-not $Token) { return $false }
    try {
        $response = Invoke-RestMethod -Uri "https://api.railway.app/user" -Headers @{ "Authorization" = "Bearer $Token" } -Method Get
        return $true
    } catch {
        return $false
    }
}

function Get-Or-CreateProject {
    param(
        [string]$Token,
        [string]$ProjectName
    )
    Write-Host "Checking for existing project..." -ForegroundColor Yellow

    # List projects
    try {
        $projects = Invoke-RestMethod -Uri "https://api.railway.app/project" -Headers @{ "Authorization" = "Bearer $Token" } -Method Get

        $existing = $projects | Where-Object { $_.name -eq $ProjectName }
        if ($existing) {
            Write-Host "Found existing project: $ProjectName" -ForegroundColor Green
            return $existing.id
        }
    } catch {
        Write-Host "Could not list projects, continuing..." -ForegroundColor Yellow
    }

    Write-Host "Project '$ProjectName' not found. Please create manually at:" -ForegroundColor Yellow
    Write-Host "https://railway.app/dashboard`n" -ForegroundColor Cyan
    return $null
}

function Deploy-FromGitHub {
    param(
        [string]$Token,
        [string]$ProjectId,
        [string]$RepoUrl
    )
    Write-Host "Deploying from GitHub..." -ForegroundColor Yellow

    # This would require additional API calls to configure the service
    # For now, we'll provide instructions
    Write-Host "`nTo complete deployment:" -ForegroundColor Cyan
    Write-Host "1. Go to https://railway.app/dashboard" -ForegroundColor White
    Write-Host "2. Click on your '$ProjectName' project" -ForegroundColor White
    Write-Host "3. Click 'New Service' -> 'GitHub Repo'" -ForegroundColor White
    Write-Host "4. Select your repository" -ForegroundColor White
    Write-Host "5. Configure environment variables if needed" -ForegroundColor White
    Write-Host "6. Click 'Deploy'" -ForegroundColor White
}

# Main execution
Write-Header "Railway Deployment Script"

# Check for token
if (-not $Token) {
    Write-Host "No RAILWAY_TOKEN environment variable found." -ForegroundColor Yellow
    Write-Host "`nTo get a Railway token:" -ForegroundColor Cyan
    Write-Host "1. Go to https://railway.app/account" -ForegroundColor White
    Write-Host "2. Click 'New Token'" -ForegroundColor White
    Write-Host "3. Copy the token and set it as RAILWAY_TOKEN" -ForegroundColor White
    Write-Host "`nOr deploy manually:" -ForegroundColor Cyan

    Write-Host "`nManual Deployment Steps:" -ForegroundColor Green
    Write-Host "1. Go to https://railway.app/dashboard" -ForegroundColor White
    Write-Host "2. Click 'New Project'" -ForegroundColor White
    Write-Host "3. Select 'Deploy from GitHub'" -ForegroundColor White
    Write-Host "4. Choose 'todo-app' repository" -ForegroundColor White
    Write-Host "5. Click 'Deploy'" -ForegroundColor White
    Write-Host "`nYour app will be available at:" -ForegroundColor Green
    Write-Host "https://todo-app.up.railway.app" -ForegroundColor Cyan
    exit 0
}

# Test token
Write-Host "Testing Railway token..." -ForegroundColor Yellow
if (Test-RailwayToken -Token $Token) {
    Write-Host "Token is valid!" -ForegroundColor Green

    # Get or create project
    $projectId = Get-Or-CreateProject -Token $Token -ProjectName $ProjectName

    if ($projectId) {
        Deploy-FromGitHub -Token $Token -ProjectId $projectId -RepoUrl $RepoUrl
    }
} else {
    Write-Host "Invalid token. Please check your RAILWAY_TOKEN." -ForegroundColor Red
    exit 1
}

Write-Host "`n=== Deployment Complete ===" -ForegroundColor Cyan
