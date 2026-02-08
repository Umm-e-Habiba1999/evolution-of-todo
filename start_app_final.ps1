# PowerShell script to start both backend and frontend with port management

Write-Host "🚀 Starting Todo App - Full Stack" -ForegroundColor Green

# Function to kill processes on specific ports
function Kill-Port($port) {
    try {
        $existingProc = Get-NetTCPConnection -LocalPort $port -ErrorAction SilentlyContinue
        if ($existingProc) {
            Write-Host "🧹 Killing process on port $port" -ForegroundColor Yellow
            Stop-Process -Id $existingProc.OwningProcess -Force
            Start-Sleep -Seconds 1
        }
    } catch {
        # Port not in use, continue
    }
}

# Kill backend port
Kill-Port 8000

# Start backend server
Write-Host "📡 Starting Backend Server..." -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-Command", "
    Set-Location '$PSScriptRoot';
    Write-Host 'Starting FastAPI server on http://127.0.0.1:8000' -ForegroundColor Green;
    Write-Host 'Backend server logs will appear here...' -ForegroundColor Yellow;
    python -m uvicorn src.phase2.main:app --host 127.0.0.1 --port 8000 --reload
" -WindowStyle Normal

Write-Host "⏳ Waiting for backend to initialize..." -ForegroundColor Yellow
Start-Sleep -Seconds 8

# Kill frontend ports
Kill-Port 3000
Kill-Port 3001
Kill-Port 3002

# Start frontend server
Write-Host "📱 Starting Frontend Server..." -ForegroundColor Cyan
Set-Location "$PSScriptRoot\frontend"

# Install dependencies if needed
if (!(Test-Path "node_modules")) {
    Write-Host "📦 Installing frontend dependencies..." -ForegroundColor Yellow
    npm install
}

# Set environment and start frontend
$env:NEXT_PUBLIC_API_URL="http://127.0.0.1:8000"
$env:NEXT_PUBLIC_BETTER_AUTH_URL="http://127.0.0.1:8000"

Start-Process powershell -ArgumentList "-Command", "
    Set-Location '$PSScriptRoot\frontend';
    Write-Host 'Starting Next.js frontend on http://localhost:3000' -ForegroundColor Green;
    Write-Host 'Frontend server logs will appear here...' -ForegroundColor Yellow;
    npm run dev
" -WindowStyle Normal

Write-Host "⏳ Waiting for frontend to start..." -ForegroundColor Yellow
Start-Sleep -Seconds 10

# Open browsers
Write-Host "🌐 Opening applications in browser..." -ForegroundColor Magenta
Start-Sleep -Seconds 3
Start-Process "http://127.0.0.1:8000/docs"  # Backend docs
Start-Process "http://localhost:3000"        # Frontend

Write-Host "" -ForegroundColor White
Write-Host "🎉 Todo App Started Successfully!" -ForegroundColor Green
Write-Host "📡 Backend: http://127.0.0.1:8000/docs" -ForegroundColor White
Write-Host "📱 Frontend: http://localhost:3000" -ForegroundColor White
Write-Host "🔐 Login: http://localhost:3000/login" -ForegroundColor White
Write-Host "" -ForegroundColor White
Write-Host "💡 Tip: Both servers are running in separate windows" -ForegroundColor Yellow