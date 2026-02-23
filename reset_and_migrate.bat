@echo off
REM Script to reset database and run migrations
REM Run this on Windows

echo ==========================================
echo Database Reset and Migration Script
echo ==========================================
echo.

echo Step 1: Resetting MySQL database...
mysql -u root -proot -e "DROP DATABASE IF EXISTS event_management; CREATE DATABASE event_management CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci; SHOW DATABASES LIKE 'event_management';"

if %ERRORLEVEL% NEQ 0 (
    echo [X] Database reset failed. Make sure MySQL is running.
    pause
    exit /b 1
)
echo [OK] Database reset successful!
echo.

echo Step 2: Running Django migrations...
docker-compose exec backend python manage.py migrate

if %ERRORLEVEL% NEQ 0 (
    echo [X] Migrations failed.
    pause
    exit /b 1
)
echo [OK] Migrations applied successfully!
echo.

echo Step 3: Creating superuser...
docker-compose exec backend python manage.py shell < nul 2>&1 | findstr /C:"admin" >nul
docker-compose exec backend python manage.py createsuperuser --noinput --username admin --email admin@example.com 2>nul

echo [OK] Setup complete (superuser may already exist)
echo.

echo ==========================================
echo Setup complete!
echo ==========================================
echo.
echo You can now:
echo   - Access frontend: http://localhost:3000
echo   - Access admin: http://localhost:8000/admin
echo   - Try to login/register
echo.
pause
