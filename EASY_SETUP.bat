@echo off
echo ========================================
echo EVENT MANAGEMENT PLATFORM
echo EASY SETUP - NO MYSQL NEEDED!
echo ========================================
echo.
echo This setup uses SQLite database (built into Python)
echo You don't need to install MySQL!
echo.
pause

cd backend

echo.
echo Step 1: Installing Python packages...
py -m pip install Django djangorestframework djangorestframework-simplejwt django-cors-headers django-filter python-dotenv Pillow --quiet

echo.
echo Step 2: Setting up database...
py manage.py makemigrations
py manage.py migrate

echo.
echo Step 3: Creating admin account...
echo.
echo Please create an admin account:
echo - Username: (example: admin)
echo - Email: (your email)
echo - Password: (remember this!)
echo.
py manage.py createsuperuser

echo.
echo ========================================
echo SETUP COMPLETE! 🎉
echo ========================================
echo.
echo Starting backend server...
echo Backend: http://localhost:8000
echo Admin: http://localhost:8000/admin
echo.
echo NEXT: Open RUN_FRONTEND.bat to start the website
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.
py manage.py runserver
