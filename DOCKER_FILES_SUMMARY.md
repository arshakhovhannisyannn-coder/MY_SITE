# Docker Files Summary

This document lists all Docker-related files created for the Event Management Platform.

## Files Created

### Root Level

1. **docker-compose.yml**
   - Orchestrates all services (MySQL, Backend, Frontend)
   - Defines networks, volumes, and environment variables
   - Configures service dependencies and health checks

2. **docker-start.sh**
   - Interactive startup script for easy management
   - Provides menu-driven interface for common tasks
   - Make executable: `chmod +x docker-start.sh`

3. **.env.docker**
   - Template for environment variables
   - Copy to `.env` and customize for your deployment
   - Contains SECRET_KEY, Cloudinary, and email settings

4. **.dockerignore**
   - Excludes unnecessary files from Docker context
   - Reduces build time and image size

5. **DOCKER_README.md**
   - Comprehensive documentation
   - Installation, deployment, troubleshooting guides
   - Production best practices

6. **DOCKER_QUICK_START.md**
   - Simplified quick start guide
   - Essential commands only
   - Perfect for first-time setup

### Backend Directory (backend/)

1. **Dockerfile**
   - Python 3.11 slim base image
   - Installs MySQL client libraries
   - Sets up Django application
   - Uses gunicorn for production server

2. **docker-entrypoint.sh**
   - Startup script that runs on container start
   - Waits for MySQL to be ready
   - Runs migrations automatically
   - Creates superuser (admin/admin123)
   - Collects static files

3. **.dockerignore**
   - Excludes venv, __pycache__, .env files
   - Prevents unnecessary files in image

4. **requirements.txt** (updated)
   - Added gunicorn==21.2.0 for production server

### Frontend Directory (frontend/)

1. **Dockerfile**
   - Multi-stage build (Node.js + Nginx)
   - Optimized production build
   - Serves static files with Nginx

2. **nginx.conf**
   - Nginx configuration for React app
   - Handles React Router (SPA routing)
   - Enables Gzip compression
   - Sets security headers
   - Configures asset caching

3. **.dockerignore**
   - Excludes node_modules, build directory
   - Reduces build context size

4. **.env.docker**
   - Environment variables for React build
   - API URL configuration

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                      Docker Network                          │
│                                                              │
│  ┌──────────────┐      ┌──────────────┐      ┌──────────┐ │
│  │   Frontend   │      │   Backend    │      │  MySQL   │ │
│  │   (React)    │─────▶│   (Django)   │─────▶│    DB    │ │
│  │  Port: 3000  │      │  Port: 8000  │      │Port: 3306│ │
│  │   (Nginx)    │      │  (Gunicorn)  │      │          │ │
│  └──────────────┘      └──────────────┘      └──────────┘ │
│                                                              │
└─────────────────────────────────────────────────────────────┘

Volumes:
- mysql_data: Persistent database storage
- static_volume: Django static files
- media_volume: User uploaded files
```

## Service Details

### MySQL Database
- **Image:** mysql:8.0
- **Container Name:** event_management_db
- **Port:** 3306
- **Database:** event_management
- **User:** eventuser
- **Password:** eventpassword
- **Features:**
  - Health check configured
  - Persistent volume for data
  - Automatic initialization

### Django Backend
- **Build:** Custom (backend/Dockerfile)
- **Container Name:** event_management_backend
- **Port:** 8000
- **Server:** Gunicorn with 3 workers
- **Features:**
  - Auto-runs migrations on startup
  - Creates default superuser
  - Collects static files
  - Health check via MySQL dependency
  - Environment-based configuration

### React Frontend
- **Build:** Multi-stage (backend/Dockerfile)
- **Container Name:** event_management_frontend
- **Port:** 3000 (mapped to 80 internally)
- **Server:** Nginx
- **Features:**
  - Production-optimized build
  - Gzip compression
  - Static asset caching
  - SPA routing support
  - Security headers

## Environment Variables

### Backend (.env)
```bash
SECRET_KEY=your-secret-key
DEBUG=False
ALLOWED_HOSTS=localhost,127.0.0.1
DB_NAME=event_management
DB_USER=eventuser
DB_PASSWORD=eventpassword
DB_HOST=db
DB_PORT=3306
FRONTEND_URL=http://localhost:3000
CLOUDINARY_CLOUD_NAME=
CLOUDINARY_API_KEY=
CLOUDINARY_API_SECRET=
```

### Frontend (.env.docker)
```bash
REACT_APP_API_URL=http://localhost:8000/api
REACT_APP_MEDIA_URL=http://localhost:8000/media
```

## Usage Examples

### Basic Usage
```bash
# Start everything
docker-compose up -d --build

# View logs
docker-compose logs -f

# Stop everything
docker-compose down
```

### Using the Helper Script
```bash
# Make executable
chmod +x docker-start.sh

# Run interactive menu
./docker-start.sh
```

### Management Commands
```bash
# Access backend shell
docker-compose exec backend bash

# Run Django commands
docker-compose exec backend python manage.py [command]

# Access database
docker-compose exec db mysql -u eventuser -peventpassword event_management

# View specific service logs
docker-compose logs -f backend
```

## Customization Points

1. **Scaling Workers** (docker-compose.yml)
   - Modify gunicorn workers: `--workers 4`

2. **Database Credentials** (docker-compose.yml)
   - Change MYSQL_PASSWORD, MYSQL_USER

3. **Ports** (docker-compose.yml)
   - Change host ports: `"8080:8000"`

4. **Production Settings** (.env)
   - Update SECRET_KEY
   - Configure email settings
   - Add Cloudinary credentials

5. **Resource Limits** (docker-compose.yml)
   - Add memory/CPU limits per service

## Next Steps

1. ✅ All Docker files created
2. 📝 Review and customize .env.docker
3. 🚀 Run `docker-compose up -d --build`
4. 🔐 Change admin password after first login
5. 📧 Configure email settings for production
6. ☁️ Set up Cloudinary for media storage (optional)
7. 🔒 Set up HTTPS/SSL for production

## Security Reminders

- ⚠️ Change the default admin password (admin/admin123)
- ⚠️ Generate a secure SECRET_KEY for production
- ⚠️ Update MySQL credentials in docker-compose.yml
- ⚠️ Set DEBUG=False in production
- ⚠️ Configure ALLOWED_HOSTS with your domain
- ⚠️ Set up SSL/HTTPS for production deployment
- ⚠️ Never commit .env files to version control

## Support

For detailed documentation, see:
- [DOCKER_README.md](DOCKER_README.md) - Complete guide
- [DOCKER_QUICK_START.md](DOCKER_QUICK_START.md) - Quick reference

For issues, check the logs:
```bash
docker-compose logs -f [service_name]
```
