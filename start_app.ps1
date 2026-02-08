# Qwen Full Hackathon Todo App Setup (Auto Backend + Frontend)
# PowerShell script to set up and run the Todo App backend and frontend

Write-Host "🚀 Starting Todo App Setup..." -ForegroundColor Green

# 1️⃣ Activate Python Virtual Environment
Write-Host " activating Python virtual environment..." -ForegroundColor Yellow
$venvPath = "E:\hackahton2\evolution-of-todo\.venv\Scripts\Activate.ps1"
if (Test-Path $venvPath) {
    & $venvPath
    Write-Host "✅ Virtual environment activated" -ForegroundColor Green
} else {
    Write-Host "⚠️  Virtual environment not found at $venvPath" -ForegroundColor Yellow
    Write-Host "💡 Installing dependencies in current environment..." -ForegroundColor Cyan

    # Install requirements if virtual environment doesn't exist
    $reqPath = "E:\hackahton2\evolution-of-todo\requirements.txt"
    if (Test-Path $reqPath) {
        pip install -r $reqPath
        Write-Host "✅ Dependencies installed" -ForegroundColor Green
    } else {
        Write-Host "❌ Requirements file not found" -ForegroundColor Red
        exit 1
    }
}

# Change to project directory
Set-Location "E:\hackahton2\evolution-of-todo"
Write-Host "📂 Changed to project directory" -ForegroundColor Green

# 2️⃣ Backend Setup & Run
Write-Host "⚙️  Setting up backend server..." -ForegroundColor Yellow

# Create a temporary Python script to run the server with CORS
$corsScript = @"
import sys
import os
from pathlib import Path

# Add the src directory to the Python path
src_dir = Path(__file__).parent / "src"
sys.path.insert(0, str(src_dir))

# Import and configure the app with CORS
from phase2.main import app
from fastapi.middleware.cors import CORSMiddleware

# Add CORS middleware automatically
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # development only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Start server
import uvicorn
print("🚀 Todo API server starting on http://0.0.0.0:8000")
print("💡 Press Ctrl+C to stop the server")
uvicorn.run("src.phase2.main:app", host="0.0.0.0", port=8000, reload=True)
"@

# Write the script to a temporary file
$tempScriptPath = Join-Path $env:TEMP "backend_server_with_cors.py"
$corsScript | Out-File -FilePath $tempScriptPath -Encoding UTF8

Write-Host "🔧 Added CORS middleware to backend" -ForegroundColor Green

# Start the backend server in a background job
$backendJob = Start-Job -ScriptBlock {
    param($scriptPath)
    & python $scriptPath
} -ArgumentList $tempScriptPath

Write-Host "⚡ Backend server started in background job" -ForegroundColor Green

# Wait a bit for the server to start
Start-Sleep -Seconds 3

# Check if the backend job is running
if (Get-Job -Id $backendJob.Id | Where-Object {$_.State -eq "Running"}) {
    Write-Host "✅ Backend server is running on http://localhost:8000" -ForegroundColor Green
} else {
    Write-Host "❌ Backend server failed to start" -ForegroundColor Red
    Receive-Job $backendJob
    exit 1
}

# 3️⃣ Frontend Cleanup
Write-Host "🧹 Cleaning up frontend cache..." -ForegroundColor Yellow
$frontendDir = "E:\hackahton2\evolution-of-todo\frontend"
Set-Location $frontendDir

# Remove .next directory if it exists
$nextDir = Join-Path $frontendDir ".next"
if (Test-Path $nextDir) {
    Remove-Item -Recurse -Force $nextDir
    Write-Host "✅ Removed .next directory" -ForegroundColor Green
} else {
    Write-Host "⚠️  .next directory not found, skipping removal" -ForegroundColor Yellow
}

# Install frontend dependencies if node_modules doesn't exist
$nodeModulesDir = Join-Path $frontendDir "node_modules"
if (-not (Test-Path $nodeModulesDir)) {
    Write-Host "📦 Installing frontend dependencies..." -ForegroundColor Yellow
    npm install
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✅ Frontend dependencies installed" -ForegroundColor Green
    } else {
        Write-Host "❌ Failed to install frontend dependencies" -ForegroundColor Red
        exit 1
    }
} else {
    Write-Host "✅ Frontend dependencies already installed" -ForegroundColor Green
}

# Set environment variable for backend URL
$env:NEXT_PUBLIC_BACKEND_URL = "http://localhost:8000"

# Start the frontend server in a background job
Write-Host "⚡ Starting frontend server..." -ForegroundColor Yellow
$frontendJob = Start-Job -ScriptBlock {
    Set-Location "E:\hackahton2\evolution-of-todo\frontend"
    $env:NEXT_PUBLIC_BACKEND_URL = "http://localhost:8000"
    & npm run dev
}

Write-Host "🌐 Frontend server started in background job" -ForegroundColor Green

# Wait a bit for the frontend to start
Start-Sleep -Seconds 3

# Check if the frontend job is running
if (Get-Job -Id $frontendJob.Id | Where-Object {$_.State -eq "Running"}) {
    Write-Host "✅ Frontend server is running on http://localhost:3000" -ForegroundColor Green
} else {
    Write-Host "❌ Frontend server failed to start" -ForegroundColor Red
    Receive-Job $frontendJob
    exit 1
}

Write-Host "" -ForegroundColor White
Write-Host "🎉 Todo App Setup Complete!" -ForegroundColor Green
Write-Host "" -ForegroundColor White
Write-Host "🔗 Backend: http://localhost:8000" -ForegroundColor Cyan
Write-Host "🔗 Frontend: http://localhost:3000" -ForegroundColor Cyan
Write-Host "" -ForegroundColor White
Write-Host "💡 The application is now running in the background" -ForegroundColor Yellow
Write-Host "🔧 You can access the Todo App in your browser" -ForegroundColor Yellow
Write-Host "" -ForegroundColor White

# Show job status
Write-Host "📊 Background Jobs Status:" -ForegroundColor Magenta
Get-Job | Format-Table -Property Id, Name, State, HasMoreData