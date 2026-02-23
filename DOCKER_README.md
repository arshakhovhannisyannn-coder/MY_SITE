# Docker Deployment Guide

This guide will help you run the Event Management Platform using Docker on a Linux environment.

## Prerequisites

- Docker Engine 20.10+ installed
- Docker Compose 1.29+ installed
- At least 4GB of available RAM
- At least 10GB of available disk space

### Installing Docker on Linux

```bash
# Update package index
sudo apt-get update

# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Install Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

# Add your user to docker group (optional - to run docker without sudo)
sudo usermod -aG docker $USER
newgrp docker
```

## Quick Start

### 1. Clone or Copy the Project

```bash
cd /path/to/project
```

### 2. Configure Environment Variables (Optional)

```bash
# Copy the environment template
cp .env.docker .env

# Edit the .env file and set your values
nano .env
```

**Important:** Generate a secure SECRET_KEY for production:
```bash
python3 -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'
```

### 3. Build and Start Services

```bash
# Build and start all services
docker-compose up -d --build

# View logs
docker-compose logs -f

# Check status
docker-compose ps
```

### 4. Access the Application

- **Frontend:** http://localhost:3000
- **Backend API:** http://localhost:8000
- **Admin Panel:** http://localhost:8000/admin
  - Username: `admin`
  - Password: `admin123`

**Important:** Change the admin password immediately after first login!

## Common Commands

### Service Management

```bash
# Start services
docker-compose up -d

# Stop services
docker-compose down

# Restart services
docker-compose restart

# Stop services and remove volumes (WARNING: deletes database data)
docker-compose down -v

# View logs
docker-compose logs -f [service_name]

# View logs for specific service
docker-compose logs -f backend
docker-compose logs -f frontend
docker-compose logs -f db
```

### Database Management

```bash
# Access MySQL shell
docker-compose exec db mysql -u eventuser -peventpassword event_management

# Backup database
docker-compose exec db mysqldump -u eventuser -peventpassword event_management > backup.sql

# Restore database
docker-compose exec -T db mysql -u eventuser -peventpassword event_management < backup.sql

# View database logs
docker-compose logs db
```

### Django Management

```bash
# Run migrations
docker-compose exec backend python manage.py migrate

# Create superuser
docker-compose exec backend python manage.py createsuperuser

# Collect static files
docker-compose exec backend python manage.py collectstatic --noinput

# Access Django shell
docker-compose exec backend python manage.py shell

# Run Django commands
docker-compose exec backend python manage.py [command]
```

### Container Access

```bash
# Access backend container shell
docker-compose exec backend bash

# Access frontend container shell
docker-compose exec frontend sh

# Access database container shell
docker-compose exec db bash
```

### Monitoring and Debugging

```bash
# View resource usage
docker stats

# Inspect a service
docker-compose exec backend ps aux

# Check container health
docker-compose ps

# View detailed service info
docker inspect event_management_backend
```

## Project Structure

```
Project/
├── backend/
│   ├── Dockerfile              # Backend container definition
│   ├── docker-entrypoint.sh    # Backend startup script
│   ├── .dockerignore           # Files to exclude from build
│   └── requirements.txt        # Python dependencies
├── frontend/
│   ├── Dockerfile              # Frontend container definition
│   ├── nginx.conf              # Nginx configuration
│   └── .dockerignore           # Files to exclude from build
├── docker-compose.yml          # Multi-container orchestration
├── .env.docker                 # Environment template
└── DOCKER_README.md           # This file
```

## Services Architecture

### 1. Database (MySQL)
- **Container:** `event_management_db`
- **Port:** 3306
- **Credentials:**
  - Database: `event_management`
  - User: `eventuser`
  - Password: `eventpassword`
- **Volume:** `mysql_data` (persistent storage)

### 2. Backend (Django)
- **Container:** `event_management_backend`
- **Port:** 8000
- **Server:** Gunicorn with 3 workers
- **Volumes:**
  - Source code (development)
  - Static files
  - Media files

### 3. Frontend (React)
- **Container:** `event_management_frontend`
- **Port:** 3000 (mapped to 80 internally)
- **Server:** Nginx
- **Features:**
  - Production-optimized build
  - Gzip compression
  - Static asset caching

## Production Deployment

### Security Checklist

1. **Change Default Credentials**
   ```bash
   # Change admin password via admin panel
   # Update MySQL credentials in docker-compose.yml
   ```

2. **Generate Strong SECRET_KEY**
   ```bash
   python3 -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'
   ```

3. **Update Environment Variables**
   - Set `DEBUG=False` (already set in docker-compose.yml)
   - Update `ALLOWED_HOSTS` with your domain
   - Configure email settings for production
   - Add Cloudinary credentials for media storage

4. **Configure HTTPS**
   - Set up reverse proxy (nginx/traefik) with SSL certificates
   - Use Let's Encrypt for free SSL certificates

5. **Update docker-compose.yml**
   ```yaml
   backend:
     environment:
       - ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
       - FRONTEND_URL=https://yourdomain.com
   ```

### Performance Optimization

1. **Increase Gunicorn Workers** (in docker-compose.yml)
   ```yaml
   command: ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "4", "--timeout", "120", "config.wsgi:application"]
   ```

2. **Add Redis for Caching** (optional)
   Add to docker-compose.yml:
   ```yaml
   redis:
     image: redis:alpine
     container_name: event_management_redis
     ports:
       - "6379:6379"
   ```

3. **Configure Database Connection Pooling**
   Update Django settings to use connection pooling

### Backup Strategy

```bash
# Create backup script
cat > backup.sh << 'EOF'
#!/bin/bash
DATE=$(date +%Y%m%d_%H%M%S)
docker-compose exec -T db mysqldump -u eventuser -peventpassword event_management > backups/db_$DATE.sql
tar -czf backups/media_$DATE.tar.gz backend/media/
EOF

chmod +x backup.sh

# Run backup
./backup.sh

# Schedule with cron (daily at 2 AM)
crontab -e
# Add: 0 2 * * * /path/to/project/backup.sh
```

## Troubleshooting

### Backend Not Starting

```bash
# Check logs
docker-compose logs backend

# Common issues:
# 1. Database not ready - wait a few seconds and restart
docker-compose restart backend

# 2. Migration errors - run migrations manually
docker-compose exec backend python manage.py migrate

# 3. Permission errors - check file permissions
sudo chown -R $USER:$USER backend/
```

### Frontend Not Loading

```bash
# Check nginx logs
docker-compose logs frontend

# Rebuild frontend
docker-compose up -d --build frontend

# Check if backend is accessible
curl http://localhost:8000/api/
```

### Database Connection Issues

```bash
# Check if MySQL is running
docker-compose ps db

# Check MySQL logs
docker-compose logs db

# Test connection
docker-compose exec backend python manage.py dbshell

# Reset database (WARNING: deletes all data)
docker-compose down -v
docker-compose up -d
```

### Port Already in Use

```bash
# Find process using port 8000
sudo lsof -i :8000
sudo kill -9 [PID]

# Or change port in docker-compose.yml
ports:
  - "8001:8000"  # Changed from 8000:8000
```

### Out of Disk Space

```bash
# Clean up unused containers and images
docker system prune -a

# Remove unused volumes
docker volume prune

# Check disk usage
docker system df
```

## Development Mode

For development with hot-reload:

```bash
# Update docker-compose.yml backend service:
backend:
  volumes:
    - ./backend:/app  # This line enables hot-reload
  command: ["python", "manage.py", "runserver", "0.0.0.0:8000"]

# Update frontend for development:
frontend:
  command: npm start
  environment:
    - REACT_APP_API_URL=http://localhost:8000
```

## Updating the Application

```bash
# Pull latest changes (if using git)
git pull

# Rebuild and restart services
docker-compose down
docker-compose up -d --build

# Run new migrations
docker-compose exec backend python manage.py migrate

# Collect new static files
docker-compose exec backend python manage.py collectstatic --noinput
```

## Environment Variables Reference

### Backend Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| DEBUG | False | Enable Django debug mode |
| SECRET_KEY | - | Django secret key (required) |
| ALLOWED_HOSTS | localhost,127.0.0.1 | Allowed host headers |
| DB_NAME | event_management | Database name |
| DB_USER | eventuser | Database user |
| DB_PASSWORD | eventpassword | Database password |
| DB_HOST | db | Database host |
| DB_PORT | 3306 | Database port |
| FRONTEND_URL | http://localhost:3000 | Frontend URL for CORS |
| EMAIL_BACKEND | console | Email backend |
| CLOUDINARY_* | - | Cloudinary credentials (optional) |

### Frontend Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| REACT_APP_API_URL | http://localhost:8000 | Backend API URL |

## Support

For issues and questions:
1. Check logs: `docker-compose logs -f`
2. Review this documentation
3. Check Django/React documentation
4. Open an issue in the project repository

## License

This project is licensed under the MIT License.
