@echo off
REM Qwen Full Hackathon Todo App Setup (Auto Backend + Frontend)
REM Batch script to set up and run the Todo App backend and frontend

echo 🚀 Starting Todo App Setup...
echo.

REM 1️⃣ Activate Python Virtual Environment
echo activating Python virtual environment...
call E:\hackahton2\evolution-of-todo\.venv\Scripts\activate.bat
if errorlevel 1 (
    echo ❌ Failed to activate virtual environment
    echo 💡 Trying to install dependencies in current environment...
    pip install -r E:\hackahton2\evolution-of-todo\requirements.txt
    if errorlevel 1 (
        echo ❌ Failed to install dependencies
        pause
        exit /b 1
    ) else (
        echo ✅ Dependencies installed
    )
) else (
    echo ✅ Virtual environment activated
)

REM Change to project directory
cd /d E:\hackahton2\evolution-of-todo
echo 📂 Changed to project directory

REM 2️⃣ Backend Setup & Run
echo ⚙️  Setting up backend server...

REM Create a temporary Python script to run the server with CORS
echo import sys > temp_backend_server.py
echo import os >> temp_backend_server.py
echo from pathlib import Path >> temp_backend_server.py
echo. >> temp_backend_server.py
echo # Add the src directory to the Python path >> temp_backend_server.py
echo src_dir = Path(__file__).parent / "src" >> temp_backend_server.py
echo sys.path.insert(0, str(src_dir)) >> temp_backend_server.py
echo. >> temp_backend_server.py
echo # Import and configure the app with CORS >> temp_backend_server.py
echo from phase2.main import app >> temp_backend_server.py
echo from fastapi.middleware.cors import CORSMiddleware >> temp_backend_server.py
echo. >> temp_backend_server.py
echo # Add CORS middleware automatically >> temp_backend_server.py
echo app.add_middleware^( >> temp_backend_server.py
echo     CORSMiddleware, >> temp_backend_server.py
echo     allow_origins=["*"],  // development only >> temp_backend_server.py
echo     allow_credentials=True, >> temp_backend_server.py
echo     allow_methods=["*"], >> temp_backend_server.py
echo     allow_headers=["*"], >> temp_backend_server.py
echo ^) >> temp_backend_server.py
echo. >> temp_backend_server.py
echo # Start server >> temp_backend_server.py
echo import uvicorn >> temp_backend_server.py
echo print^("🚀 Todo API server starting on http://0.0.0.0:8000"^) >> temp_backend_server.py
echo print^("💡 Press Ctrl+C to stop the server"^) >> temp_backend_server.py
echo uvicorn.run^("src.phase2.main:app", host="0.0.0.0", port=8000, reload=True^) >> temp_backend_server.py

echo 🔧 Added CORS middleware to backend

REM Start the backend server in a separate window
start "Backend Server" cmd /k "python temp_backend_server.py"
echo ⚡ Backend server started in new window
timeout /t 3 /nobreak >nul

echo ✅ Backend server is running on http://localhost:8000

REM 3️⃣ Frontend Cleanup
echo 🧹 Cleaning up frontend cache...
cd /d E:\hackahton2\evolution-of-todo\frontend

REM Remove .next directory if it exists
if exist ".next" (
    rmdir /s /q ".next"
    echo ✅ Removed .next directory
) else (
    echo ⚠️  .next directory not found, skipping removal
)

REM Install frontend dependencies if node_modules doesn't exist
if not exist "node_modules" (
    echo 📦 Installing frontend dependencies...
    npm install
    if errorlevel 1 (
        echo ❌ Failed to install frontend dependencies
        pause
        exit /b 1
    ) else (
        echo ✅ Frontend dependencies installed
    )
) else (
    echo ✅ Frontend dependencies already installed
)

REM Set environment variable for backend URL
set NEXT_PUBLIC_BACKEND_URL=http://localhost:8000

REM Start the frontend server in a separate window
echo ⚡ Starting frontend server...
start "Frontend Server" cmd /k "cd /d E:\hackahton2\evolution-of-todo\frontend && npm run dev"
echo 🌐 Frontend server started in new window
timeout /t 3 /nobreak >nul

echo ✅ Frontend server is running on http://localhost:3000

echo.
echo 🎉 Todo App Setup Complete!
echo.
echo 🔗 Backend: http://localhost:8000
echo 🔗 Frontend: http://localhost:3000
echo.
echo 💡 The application is now running in separate windows
echo 🔧 You can access the Todo App in your browser
echo.

pause