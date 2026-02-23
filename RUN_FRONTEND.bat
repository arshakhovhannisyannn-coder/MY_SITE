@echo off
echo ========================================
echo EVENT MANAGEMENT PLATFORM - FRONTEND
echo ========================================
echo.

cd frontend

REM Check if node_modules exists
if not exist "node_modules" (
    echo Installing Node.js dependencies...
    echo This may take a few minutes...
    echo.
    call npm install
)

echo.
echo ========================================
echo Starting React development server...
echo Frontend URL: http://localhost:3000
echo ========================================
echo.
echo Your browser will open automatically!
echo Press Ctrl+C to stop the server
echo.
call npm start
