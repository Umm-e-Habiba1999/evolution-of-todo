@echo off
echo 🚀 Starting Todo App - Full Stack

REM Kill existing processes on ports
echo 🧹 Checking for existing processes...
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :8000') do taskkill /f /pid %%a >nul 2>&1
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :3000') do taskkill /f /pid %%a >nul 2>&1
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :3001') do taskkill /f /pid %%a >nul 2>&1
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :3002') do taskkill /f /pid %%a >nul 2>&1

echo 📡 Starting Backend Server...
start "Backend Server" cmd /k "cd /d "%~dp0" && python -m uvicorn src.phase2.main:app --host 127.0.0.1 --port 8000 --reload"

echo ⏳ Waiting for backend to initialize...
timeout /t 8 /nobreak >nul

echo 📱 Starting Frontend Server...
cd /d "%~dp0\frontend"

REM Install dependencies if needed
if not exist "node_modules" (
    echo 📦 Installing frontend dependencies...
    npm install
)

REM Start frontend
set NEXT_PUBLIC_API_URL=http://127.0.0.1:8000
set NEXT_PUBLIC_BETTER_AUTH_URL=http://127.0.0.1:8000
start "Frontend Server" cmd /k "cd /d "%~dp0\frontend" && npm run dev"

echo ⏳ Waiting for frontend to start...
timeout /t 10 /nobreak >nul

echo 🌐 Opening applications in browser...
start http://127.0.0.1:8000/docs
start http://localhost:3000

echo.
echo 🎉 Todo App Started Successfully!
echo 📡 Backend: http://127.0.0.1:8000/docs
echo 📱 Frontend: http://localhost:3000
echo 🔐 Login: http://localhost:3000/login
echo.
echo 💡 Tip: Both servers are running in separate command windows
pause