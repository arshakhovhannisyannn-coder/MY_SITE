@echo off
echo ========================================
echo Event Management Platform - Backend
echo ========================================
echo.

REM Check if virtual environment exists
if exist "venv\Scripts\activate.bat" (
    echo Activating virtual environment...
    call venv\Scripts\activate.bat
) else (
    echo Creating virtual environment...
    python -m venv venv
    call venv\Scripts\activate.bat
    echo Installing dependencies...
    pip install -r requirements.txt
)

echo.
echo Checking .env file...
if not exist ".env" (
    echo Creating .env file from example...
    copy .env.example .env
    echo.
    echo IMPORTANT: Please edit .env file with your MySQL credentials!
    echo Press any key after editing .env file...
    pause
)

echo.
echo Running migrations...
python manage.py migrate

echo.
echo ========================================
echo Starting Django development server...
echo Backend: http://localhost:8000
echo Admin: http://localhost:8000/admin
echo ========================================
echo.
python manage.py runserver
