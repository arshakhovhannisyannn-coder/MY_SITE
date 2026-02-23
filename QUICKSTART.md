# Quick Start Guide

## Prerequisites Check

Before starting, ensure you have:
- ✅ Python 3.8+ installed
- ✅ Node.js 16+ installed
- ✅ MySQL 8.0+ installed and running
- ✅ MySQL database created

## Step 1: Create MySQL Database

Open MySQL command line or MySQL Workbench and run:

```sql
CREATE DATABASE event_management CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

Or use MySQL command line:
```bash
mysql -u root -p
# Enter your password, then:
CREATE DATABASE event_management CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
exit;
```

## Step 2: Backend Setup

### Option A: Using the startup script (Recommended)

```bash
cd backend
.\start-backend.bat
```

### Option B: Manual setup

```bash
# Navigate to backend folder
cd backend

# Create virtual environment (optional but recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
# source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
copy .env.example .env

# IMPORTANT: Edit .env file with your MySQL credentials
# Open .env in a text editor and update:
# DB_NAME=event_management
# DB_USER=root
# DB_PASSWORD=your_mysql_password
# DB_HOST=localhost
# DB_PORT=3306

# Run migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser (admin account)
python manage.py createsuperuser
# Follow the prompts to create admin user

# Run the development server
python manage.py runserver
```

Backend will be available at: **http://localhost:8000**
Admin panel: **http://localhost:8000/admin**

## Step 3: Frontend Setup

Open a NEW terminal window (keep backend running):

```bash
# Navigate to frontend folder
cd frontend

# Install dependencies
npm install

# Create .env file
copy .env.example .env
# (The default values should work)

# Start the development server
npm start
```

Frontend will be available at: **http://localhost:3000**

## Step 4: Access the Application

1. Open your browser and go to **http://localhost:3000**
2. Click "Sign Up" to create a new account
3. Choose account type:
   - **Customer**: To browse and book services
   - **Service Provider**: To offer services

## Troubleshooting

### Backend Issues

**Error: "No module named 'django'"**
- Solution: Make sure you installed dependencies: `pip install -r requirements.txt`

**Error: "Access denied for user"**
- Solution: Check your `.env` file has correct MySQL username and password

**Error: "Unknown database 'event_management'"**
- Solution: Create the database in MySQL (see Step 1)

**Error: "Port 8000 is already in use"**
- Solution: Kill the process using port 8000 or use a different port:
  ```bash
  python manage.py runserver 8001
  ```

### Frontend Issues

**Error: "npm: command not found"**
- Solution: Install Node.js from https://nodejs.org/

**Error: "Port 3000 already in use"**
- Solution: The app will prompt you to use a different port (press Y)

**Error: "Failed to compile"**
- Solution: Delete `node_modules` folder and run `npm install` again

### Python Command Not Working

If `python` command doesn't work, try:
- `python3` instead of `python`
- `py` instead of `python`

Example:
```bash
py manage.py runserver
```

## Default Test Accounts

After creating your superuser, you can:

1. **Admin Account**: Use the superuser credentials you created
   - Access: http://localhost:8000/admin

2. **Test Accounts**: Create through the registration page
   - Customer Account: Register as "Customer"
   - Provider Account: Register as "Service Provider"

## What to Do After Setup

1. **Login as Admin**: http://localhost:8000/admin
   - Add Event Types (Weddings, Birthdays, Corporate Events)
   - Add Service Categories (Venues, Catering, Photography, DJ, etc.)

2. **Create Provider Account**: Register as Service Provider
   - Complete your business profile
   - Add services with photos and pricing

3. **Create Customer Account**: Register as Customer
   - Browse services
   - Create an event
   - Book services

4. **Test Features**:
   - Search and filter services
   - Create bookings
   - Leave reviews
   - Send messages
   - Check notifications

## Next Steps

- Customize the UI styling in `frontend/src/index.css`
- Add more service categories in Django admin
- Implement additional features (see README.md)
- Deploy to production (see DEPLOYMENT.md - to be created)

## Need Help?

- Check the full README.md for detailed documentation
- Review API endpoints in README.md
- Check Django logs in the terminal
- Check browser console for frontend errors (F12)

## Quick Commands Reference

### Backend
```bash
cd backend
python manage.py runserver              # Start server
python manage.py makemigrations         # Create migrations
python manage.py migrate                # Apply migrations
python manage.py createsuperuser        # Create admin user
python manage.py shell                  # Django shell
```

### Frontend
```bash
cd frontend
npm start                               # Start dev server
npm run build                           # Build for production
npm test                                # Run tests
```

## Stopping the Servers

- Press `Ctrl + C` in each terminal window
- Or close the terminal windows
