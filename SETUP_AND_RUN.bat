@echo off
echo ========================================
echo EVENT MANAGEMENT PLATFORM SETUP
echo ========================================
echo.

REM Check if MySQL database exists
echo Step 1: Checking MySQL database...
echo.
echo IMPORTANT: Make sure MySQL is running!
echo.
echo If you haven't created the database yet, you need to:
echo 1. Open MySQL Command Line Client
echo 2. Enter your root password
echo 3. Run: CREATE DATABASE event_management;
echo 4. Run: exit
echo.
pause

REM Navigate to backend
cd backend

REM Install Python dependencies
echo.
echo Step 2: Installing Python dependencies...
py -m pip install Django djangorestframework djangorestframework-simplejwt django-cors-headers django-filter python-dotenv Pillow pymysql --quiet

REM Check if .env exists
if not exist ".env" (
    echo.
    echo Step 3: Creating .env file...
    copy .env.example .env
    echo.
    echo IMPORTANT: You need to edit backend\.env file and add your MySQL password!
    echo.
    echo 1. Open: backend\.env in Notepad
    echo 2. Find: DB_PASSWORD=
    echo 3. Add your MySQL password after the = sign
    echo 4. Save the file
    echo.
    echo Press any key after you've updated the password...
    pause
)

REM Run migrations
echo.
echo Step 4: Setting up database...
py manage.py makemigrations
py manage.py migrate

REM Check if superuser exists
echo.
echo Step 5: Creating admin account...
echo.
echo You'll be asked to create an admin account (superuser).
echo This account will let you access the admin panel.
echo.
py manage.py createsuperuser

REM Start server
echo.
echo ========================================
echo SETUP COMPLETE!
echo ========================================
echo.
echo The backend server is starting...
echo Backend URL: http://localhost:8000
echo Admin Panel: http://localhost:8000/admin
echo.
echo NEXT STEP: Open another Command Prompt window and run:
echo    cd frontend
echo    npm install
echo    npm start
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.
py manage.py runserver
