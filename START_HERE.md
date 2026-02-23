# 🚀 START HERE - Quick Setup Guide

## What You Have

A complete Event Management Platform with:
- **Backend**: Django REST API (in `backend/` folder)
- **Frontend**: React application (in `frontend/` folder)

---

## ⚡ Quick Start (3 Steps)

### Step 1: Install MySQL and Create Database

**If you don't have MySQL installed:**
1. Download from: https://dev.mysql.com/downloads/installer/
2. Install and remember your root password
3. Open MySQL Command Line Client (search in Start menu)
4. Enter your root password
5. Run this command:
   ```sql
   CREATE DATABASE event_management;
   ```
6. Type `exit` and press Enter

**If you already have MySQL:**
- Just create the database using the command above

---

### Step 2: Configure Database Connection

1. Open the file: `backend\.env`
2. Find this line: `DB_PASSWORD=`
3. Add your MySQL root password after the `=` sign
   - Example: `DB_PASSWORD=mypassword123`
4. Save the file

---

### Step 3: Start the Application

**Option A - Using Scripts (Easiest):**

1. **Start Backend:**
   - Double-click: `backend\start-backend.bat`
   - Wait for "Starting development server at http://127.0.0.1:8000/"

2. **Start Frontend (in new window):**
   - Double-click: `frontend\start-frontend.bat`
   - Browser will open automatically at http://localhost:3000

**Option B - Using Commands:**

Open PowerShell/Command Prompt in the Project folder:

```bash
# Terminal 1 - Backend
cd backend
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

```bash
# Terminal 2 - Frontend (NEW window)
cd frontend
npm install
npm start
```

---

## ✅ After Starting

1. **Open your browser** to http://localhost:3000
2. **Create an account**:
   - Click "Sign Up"
   - Choose "Customer" or "Service Provider"
   - Fill in the form

3. **Access Admin Panel**: http://localhost:8000/admin
   - Use the superuser credentials you created
   - Add Event Types: Weddings, Birthdays, Corporate Events
   - Add Service Categories: Venues, Catering, Photography, DJ, Decoration

---

## 🔧 Troubleshooting

### Problem: "Access denied for user 'root'@'localhost'"
**Solution**:
- Check your MySQL password in `backend\.env`
- Make sure DB_PASSWORD is correct

### Problem: "Unknown database 'event_management'"
**Solution**:
- Open MySQL and create the database:
  ```sql
  CREATE DATABASE event_management;
  ```

### Problem: "python: command not found"
**Solution**:
- Try using `py` instead of `python`:
  ```bash
  py manage.py runserver
  ```

### Problem: Backend shows "Python" and stops
**Solution**:
- Make sure you're in the backend folder: `cd backend`
- Then run: `python manage.py runserver`

### Problem: Port already in use
**Solution**:
- Backend: `python manage.py runserver 8001`
- Frontend: Press 'Y' when asked to use different port

---

## 📁 What's Where?

```
Project/
├── backend/                 # Django API
│   ├── manage.py           # Django management
│   ├── .env                # Database config (edit this!)
│   ├── start-backend.bat   # Quick start script
│   └── apps/               # All features
│
├── frontend/               # React UI
│   ├── src/                # React code
│   ├── .env                # API config
│   └── start-frontend.bat  # Quick start script
│
├── README.md               # Full documentation
├── QUICKSTART.md           # Detailed setup guide
└── START_HERE.md           # This file!
```

---

## 🎯 What To Do Next

1. **Create Admin Account**: Run `python manage.py createsuperuser` in backend
2. **Add Data**: Login to admin panel and add event types and categories
3. **Test the App**: Register as provider, add services, then register as customer and book
4. **Customize**: Edit React components in `frontend/src/`

---

## 💡 Common First Steps

### Add Event Types (in Admin):
- Weddings
- Birthdays
- Corporate Events
- Conferences
- Parties

### Add Service Categories (in Admin):
- Venues & Restaurants
- Catering Services
- Photography
- Videography
- DJ Services
- Decoration
- Wedding Dresses
- Car Rental
- Makeup Artists
- Event Planning

---

## 📞 Need Help?

1. Check `QUICKSTART.md` for detailed troubleshooting
2. Check `README.md` for full documentation
3. Check terminal/console for error messages
4. Make sure MySQL is running
5. Make sure both backend and frontend servers are running

---

## 🎉 You're Ready!

Once you see:
- Backend: "Starting development server at http://127.0.0.1:8000/"
- Frontend: Browser opens to http://localhost:3000

You can start using the application! 🚀
