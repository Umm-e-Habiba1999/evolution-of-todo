# PowerShell script to start the backend server and open browser
Write-Host "[INFO] Starting Todo API server and opening browser..." -ForegroundColor Cyan

# Change to project directory
Set-Location "E:\hackahton2\evolution-of-todo"
Write-Host "[INFO] Changed to project directory" -ForegroundColor Green

# Start the server in a background job
Write-Host "[INFO] Starting backend server..." -ForegroundColor Yellow
$serverJob = Start-Job -ScriptBlock {
    Set-Location "E:\hackahton2\evolution-of-todo"
    & python run_server.py --host 127.0.0.1 --port 8000 --reload
}

# Wait a moment for the server to start
Start-Sleep -Seconds 5

# Test if the server is accessible
$serverAccessible = $false
$attempts = 0
$maxAttempts = 10

while ($attempts -lt $maxAttempts -and -not $serverAccessible) {
    try {
        $response = Invoke-WebRequest -Uri "http://localhost:8000/docs" -TimeoutSec 5 -Method Head
        if ($response.StatusCode -eq 200) {
            $serverAccessible = $true
            Write-Host "[SUCCESS] Server is accessible at http://localhost:8000" -ForegroundColor Green
        }
    } catch {
        Write-Host "." -NoNewline
        Start-Sleep -Seconds 2
        $attempts++
    }
}

if ($serverAccessible) {
    # Open the API documentation in the default browser
    Write-Host "`n[INFO] Opening API documentation in browser..." -ForegroundColor Green
    Start-Process "http://localhost:8000/docs"

    # Also open the alternative ReDoc documentation
    Start-Process "http://localhost:8000/redoc"

    Write-Host "`n[SUCCESS] Todo API server is running!" -ForegroundColor Green
    Write-Host "[INFO] API Documentation: http://localhost:8000/docs" -ForegroundColor Cyan
    Write-Host "[INFO] Alternative Docs: http://localhost:8000/redoc" -ForegroundColor Cyan
    Write-Host "[INFO] Server is running in background job (ID: $($serverJob.Id))" -ForegroundColor Cyan

    Write-Host "`n[INFO] To stop the server, run: Stop-Job -Id $($serverJob.Id)" -ForegroundColor Yellow
} else {
    Write-Host "`n[ERROR] Server did not start properly within the timeout period" -ForegroundColor Red
    Stop-Job $serverJob -ErrorAction SilentlyContinue
    Remove-Job $serverJob -ErrorAction SilentlyContinue
    exit 1
}