@echo off
echo ========================================
echo Event Management Platform - Frontend
echo ========================================
echo.

REM Check if node_modules exists
if not exist "node_modules" (
    echo Installing dependencies...
    call npm install
)

echo Checking .env file...
if not exist ".env" (
    echo Creating .env file from example...
    copy .env.example .env
)

echo.
echo ========================================
echo Starting React development server...
echo Frontend: http://localhost:3000
echo ========================================
echo.
call npm start
