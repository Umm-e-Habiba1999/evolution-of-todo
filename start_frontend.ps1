# PowerShell script to start the frontend and handle port conflicts

Write-Host "🚀 Starting Todo App Frontend..." -ForegroundColor Green

try {
    # Kill any existing processes on common frontend ports (3000-3002)
    $ports = 3000, 3001, 3002

    foreach ($port in $ports) {
        $existingProc = Get-NetTCPConnection -LocalPort $port -ErrorAction SilentlyContinue
        if ($existingProc) {
            Write-Host "🧹 Killing process on port $port" -ForegroundColor Yellow
            Stop-Process -Id $existingProc.OwningProcess -Force
        }
    }
} catch {
    # Ports are not in use, continue
}

# Navigate to frontend directory
Set-Location "$PSScriptRoot\frontend"

# Install dependencies if node_modules doesn't exist
if (-not (Test-Path "node_modules")) {
    Write-Host "📦 Installing frontend dependencies..." -ForegroundColor Yellow
    npm install
}

# Set environment variable for backend URL
$env:NEXT_PUBLIC_BETTER_AUTH_URL = "http://127.0.0.1:8000"

# Start the frontend on port 3000 (will auto-detect if busy)
Write-Host "📱 Starting frontend on port 3000..." -ForegroundColor Green
npm run dev