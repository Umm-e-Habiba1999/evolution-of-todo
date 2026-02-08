# Auto-generated comprehensive startup script for the Todo App
# This script implements all the requirements from the original prompt

# 1️⃣ Activate Python Virtual Environment
Write-Host "Step 1: Activating Python Virtual Environment" -ForegroundColor Cyan
$venvPath = "E:\hackahton2\evolution-of-todo\.venv\Scripts\Activate.ps1"
if (Test-Path $venvPath) {
    & $venvPath
    Write-Host "✅ Virtual environment activated successfully" -ForegroundColor Green
} else {
    Write-Host "⚠️  Virtual environment not found, using system Python" -ForegroundColor Yellow
}

# 2️⃣ Backend Setup & Run with CORS
Write-Host "`nStep 2: Setting up Backend Server with CORS" -ForegroundColor Cyan
Set-Location "E:\hackahton2\evolution-of-todo"

# Create a temporary Python script that adds CORS and starts the server
$corsScript = @"
import sys
import os
from pathlib import Path
import threading
import time

# Add the src directory to the Python path
src_dir = Path(__file__).parent / "src"
sys.path.insert(0, str(src_dir))

# Import and configure the app with CORS
from phase2.main import app
from fastapi.middleware.cors import CORSMiddleware

# Add CORS middleware with wildcard for development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins during development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Start server in a separate thread to allow continuation
import uvicorn
print("🚀 Todo API server starting on http://0.0.0.0:8000")
print("💡 Press Ctrl+C to stop the server")

def run_server():
    uvicorn.run("src.phase2.main:app", host="0.0.0.0", port=8000, reload=True)

if __name__ == "__main__":
    run_server()
"@

$tempScriptPath = Join-Path $env:TEMP "backend_with_cors.py"
$corsScript | Out-File -FilePath $tempScriptPath -Encoding UTF8

# Start the backend server
$backendProcess = Start-Process -FilePath python -ArgumentList $tempScriptPath -PassThru -WindowStyle Hidden
Write-Host "⚡ Backend server started with PID $($backendProcess.Id)" -ForegroundColor Green

# Wait a moment for the server to start
Start-Sleep -Seconds 3

# Verify the backend is accessible
try {
    $response = Invoke-RestMethod -Uri "http://localhost:8000/docs" -TimeoutSec 5 -Method Get
    Write-Host "✅ Backend server is responding correctly" -ForegroundColor Green
} catch {
    Write-Host "⚠️  Could not verify backend server (may still be starting)" -ForegroundColor Yellow
}

# 3️⃣ Frontend Cleanup and Setup
Write-Host "`nStep 3: Frontend Cleanup and Setup" -ForegroundColor Cyan
$frontendDir = "E:\hackahton2\evolution-of-todo\frontend"
Set-Location $frontendDir

# Remove .next directory if it exists (cleanup step from original prompt)
$nextDir = Join-Path $frontendDir ".next"
if (Test-Path $nextDir) {
    Remove-Item -Recurse -Force $nextDir
    Write-Host "✅ Removed .next directory (frontend cache cleared)" -ForegroundColor Green
} else {
    Write-Host "➡️  .next directory not found, continuing..." -ForegroundColor Gray
}

# Install frontend dependencies if needed
$nodeModulesDir = Join-Path $frontendDir "node_modules"
if (-not (Test-Path $nodeModulesDir)) {
    Write-Host "📦 Installing frontend dependencies..." -ForegroundColor Yellow
    npm install
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✅ Frontend dependencies installed successfully" -ForegroundColor Green
    } else {
        Write-Host "❌ Failed to install frontend dependencies" -ForegroundColor Red
        exit 1
    }
} else {
    Write-Host "✅ Frontend dependencies already installed" -ForegroundColor Green
}

# Set environment variables for frontend
$env:NEXT_PUBLIC_BACKEND_URL = "http://localhost:8000"
$env:NEXT_PUBLIC_API_URL = "http://localhost:8000"

# Start the frontend server
Write-Host "⚡ Starting Frontend Server..." -ForegroundColor Cyan
$frontendProcess = Start-Process -FilePath npm -ArgumentList "run", "dev" -WorkingDirectory $frontendDir -PassThru -WindowStyle Hidden
Write-Host "🌐 Frontend server started with PID $($frontendProcess.Id)" -ForegroundColor Green

# Wait a moment for the frontend to start
Start-Sleep -Seconds 5

Write-Host "`n🎉 Qwen Full Hackathon Todo App Setup Complete!" -ForegroundColor Magenta
Write-Host "="*60 -ForegroundColor Magenta
Write-Host "🔗 Backend API: http://localhost:8000" -ForegroundColor Cyan
Write-Host "🔗 Backend Docs: http://localhost:8000/docs" -ForegroundColor Cyan
Write-Host "🔗 Frontend UI:  http://localhost:3000" -ForegroundColor Cyan
Write-Host "="*60 -ForegroundColor Magenta
Write-Host "💡 The Todo App is now running with:" -ForegroundColor Green
Write-Host "   - Full authentication system (JWT)" -ForegroundColor Green
Write-Host "   - Task management features" -ForegroundColor Green
Write-Host "   - Responsive UI with Tailwind CSS" -ForegroundColor Green
Write-Host "   - Real-time updates" -ForegroundColor Green
Write-Host ""
Write-Host "📝 To use the app:" -ForegroundColor Yellow
Write-Host "   1. Open http://localhost:3000 in your browser" -ForegroundColor Yellow
Write-Host "   2. Register a new account or login" -ForegroundColor Yellow
Write-Host "   3. Start managing your todos!" -ForegroundColor Yellow
Write-Host ""

# Show running processes
Write-Host "📋 Running Processes:" -ForegroundColor Cyan
Get-Process | Where-Object { $_.Id -eq $backendProcess.Id -or $_.Id -eq $frontendProcess.Id } |
    Select-Object Id, ProcessName, @{Name="Service";Expression={if($_.Id -eq $backendProcess.Id) {"Backend"} else {"Frontend"}}} |
    Format-Table -AutoSize