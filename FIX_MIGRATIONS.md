# Fix Migration Issues - Step by Step Guide

## Problem

The registration endpoint returns a 500 error because the database tables don't exist. The migration history is inconsistent.

**Error:** `Migration admin.0001_initial is applied before its dependency users.0001_initial`

## Solution

You need to **drop and recreate** the database, then run migrations fresh.

---

## 🚀 Quick Fix (Choose One Method)

### Method 1: Using MySQL Workbench (Easiest)

1. Open **MySQL Workbench**
2. Connect to your local MySQL server (localhost)
3. Click the **SQL** icon to open a new query tab
4. **Copy and paste** this SQL:

```sql
DROP DATABASE IF EXISTS event_management;
CREATE DATABASE event_management CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

5. Click **Execute** (⚡ lightning bolt icon) or press `Ctrl+Enter`
6. You should see: `1 row(s) affected`

7. **Now run migrations** - Open PowerShell/Command Prompt in your project directory:

```bash
docker-compose exec backend python manage.py migrate
```

8. **Create superuser**:

```bash
docker-compose exec backend python manage.py createsuperuser --username admin --email admin@example.com
```

When prompted for password, enter: `admin123`

---

### Method 2: Using MySQL Command Line

1. Open **Command Prompt** or **PowerShell**
2. Connect to MySQL:

```bash
mysql -u root -proot
```

3. Run these SQL commands:

```sql
DROP DATABASE IF EXISTS event_management;
CREATE DATABASE event_management CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
EXIT;
```

4. **Run migrations**:

```bash
docker-compose exec backend python manage.py migrate
```

5. **Create superuser**:

```bash
docker-compose exec backend python manage.py createsuperuser --username admin --email admin@example.com
```

Password: `admin123`

---

### Method 3: Using the Batch Script (Automated)

1. **Double-click** the file: `reset_and_migrate.bat`
2. It will automatically:
   - Drop and recreate the database
   - Run all migrations
   - Attempt to create superuser
3. Wait for "Setup complete!" message

---

## ✅ Verification Steps

After running the fix, verify everything works:

### 1. Check Backend Logs

```bash
docker-compose logs backend --tail=30
```

**You should see:**
```
Running migrations:
  Applying contenttypes.0001_initial... OK
  Applying users.0001_initial... OK
  Applying admin.0001_initial... OK
  ...
  Applying services.0002_initial... OK
  ...
```

### 2. Test Database Connection

```bash
docker-compose exec backend python manage.py dbshell
```

Then in MySQL shell:
```sql
SHOW TABLES;
EXIT;
```

**You should see many tables**, including:
- users
- services_service
- bookings_booking
- reviews_review
- etc.

### 3. Test Admin Panel

1. Open browser: http://localhost:8000/admin
2. Login with:
   - Username: `admin`
   - Password: `admin123`
3. You should see the Django admin dashboard

### 4. Test Registration (With Logging!)

1. Open browser: http://localhost:3000/register
2. Fill out the registration form
3. Submit

**Check backend logs to see detailed logging:**
```bash
docker-compose logs -f backend
```

**You should see logs like:**
```
[INFO] apps.users.views - Registration attempt - Data received: user@example.com
[INFO] apps.users.views - Serializer validation passed for: user@example.com
[INFO] apps.users.views - User created successfully: user@example.com (ID: 1, Type: customer)
[INFO] apps.users.views - Email verification token created for user: user@example.com
[INFO] apps.users.views - JWT tokens generated for user: user@example.com
```

**If there's an error, you'll see:**
```
[ERROR] apps.users.views - Unexpected error during registration: <detailed error>
```

---

## 🔧 Troubleshooting

### "Access denied for user 'root'"

Your MySQL password might be different. Check your `.env` file and update `DB_PASSWORD`.

### "Can't connect to MySQL server"

Make sure MySQL is running:
- Windows: Check Services (services.msc) for "MySQL" service
- Or open MySQL Workbench to start it

### "docker-compose command not found"

Make sure Docker Desktop is running and Docker Compose is installed.

### Tables still don't exist after migration

1. Check if migrations were actually applied:
```bash
docker-compose exec backend python manage.py showmigrations
```

All should have `[X]` marks.

2. If not, try:
```bash
docker-compose restart backend
docker-compose exec backend python manage.py migrate --run-syncdb
```

---

## 📊 What Got Fixed

1. ✅ **Added comprehensive logging** to registration and login endpoints
2. ✅ **Created missing migration directories** for all apps
3. ✅ **Generated initial migrations** for all custom models
4. ✅ **Configured Django logging** to show detailed debug info

Now when you test registration/login, you'll see exactly what's happening in the backend logs!

---

## 📝 Summary of Created Files

- `reset_and_migrate.bat` - Windows batch script for automated reset
- `reset_and_migrate.sh` - Linux/Mac bash script
- `reset_database.sql` - SQL script to drop/create database
- `FIX_MIGRATIONS.md` - This documentation file

---

## 🎯 Next Steps After Fixing

1. **Test registration**: http://localhost:3000/register
2. **Test login**: http://localhost:3000/login
3. **Browse services**: http://localhost:3000/services
4. **Check admin**: http://localhost:8000/admin
5. **Add test data** via admin panel

The services list page is fully functional and waiting for data!

---

## Need Help?

Check the logs in real-time:
```bash
docker-compose logs -f backend
```

The new logging will show you exactly what's happening during registration/login!
