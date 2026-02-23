# Docker Architecture Documentation

## System Overview

This document describes the Docker architecture for the Event Management Platform.

## Container Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                         Docker Host (Linux)                          │
│                                                                       │
│  ┌────────────────────── event_network ─────────────────────────┐  │
│  │                                                                │  │
│  │   ┌──────────────────────────────────────────────────────┐   │  │
│  │   │            Frontend Container                         │   │  │
│  │   │  Name: event_management_frontend                     │   │  │
│  │   │                                                       │   │  │
│  │   │  ┌────────────────────────────────┐                 │   │  │
│  │   │  │   Nginx (Port 80)              │                 │   │  │
│  │   │  │   Serves React Build           │                 │   │  │
│  │   │  │   - Gzip Compression           │                 │   │  │
│  │   │  │   - Static Caching             │                 │   │  │
│  │   │  │   - SPA Routing                │                 │   │  │
│  │   │  └────────────────────────────────┘                 │   │  │
│  │   │                                                       │   │  │
│  │   │  Exposed: 0.0.0.0:3000 → 80                         │   │  │
│  │   └──────────────────┬────────────────────────────────┬──   │  │
│  │                      │ HTTP Requests                   │      │  │
│  │                      ▼                                 │      │  │
│  │   ┌──────────────────────────────────────────────────┐│      │  │
│  │   │            Backend Container                      ││      │  │
│  │   │  Name: event_management_backend                  ││      │  │
│  │   │                                                    ││      │  │
│  │   │  ┌────────────────────────────────┐              ││      │  │
│  │   │  │   Gunicorn (Port 8000)         │              ││      │  │
│  │   │  │   Workers: 3                   │              ││      │  │
│  │   │  │                                 │              ││      │  │
│  │   │  │   ┌─────────────────────────┐  │              ││      │  │
│  │   │  │   │  Django 5.0.1           │  │              ││      │  │
│  │   │  │   │  - REST API             │  │              ││      │  │
│  │   │  │   │  - Admin Panel          │  │              ││      │  │
│  │   │  │   │  - ORM                  │  │              ││      │  │
│  │   │  │   │  - Authentication       │  │              ││      │  │
│  │   │  │   └─────────────────────────┘  │              ││      │  │
│  │   │  └────────────────────────────────┘              ││      │  │
│  │   │                                                    ││      │  │
│  │   │  Exposed: 0.0.0.0:8000 → 8000                    ││      │  │
│  │   │                                                    ││      │  │
│  │   │  Volumes:                                          ││      │  │
│  │   │  - ./backend → /app (development)                 ││      │  │
│  │   │  - static_volume → /app/static                    ││      │  │
│  │   │  - media_volume → /app/media                      ││      │  │
│  │   └──────────────────┬─────────────────────────────────┘      │  │
│  │                      │ MySQL Protocol                         │  │
│  │                      ▼                                         │  │
│  │   ┌──────────────────────────────────────────────────┐        │  │
│  │   │            Database Container                     │        │  │
│  │   │  Name: event_management_db                       │        │  │
│  │   │                                                    │        │  │
│  │   │  ┌────────────────────────────────┐              │        │  │
│  │   │  │   MySQL 8.0 (Port 3306)        │              │        │  │
│  │   │  │                                 │              │        │  │
│  │   │  │   Database: event_management   │              │        │  │
│  │   │  │   User: eventuser              │              │        │  │
│  │   │  │   Charset: utf8mb4             │              │        │  │
│  │   │  │                                 │              │        │  │
│  │   │  │   Health Check: mysqladmin ping│              │        │  │
│  │   │  └────────────────────────────────┘              │        │  │
│  │   │                                                    │        │  │
│  │   │  Exposed: 0.0.0.0:3306 → 3306 (optional)        │        │  │
│  │   │                                                    │        │  │
│  │   │  Volumes:                                          │        │  │
│  │   │  - mysql_data → /var/lib/mysql (persistent)      │        │  │
│  │   └────────────────────────────────────────────────────        │  │
│  │                                                                │  │
│  └────────────────────────────────────────────────────────────────┘  │
│                                                                       │
│  ┌──────────────── Persistent Volumes ───────────────────┐          │
│  │  - mysql_data: Database storage                        │          │
│  │  - static_volume: Django static files                  │          │
│  │  - media_volume: User uploaded files                   │          │
│  └────────────────────────────────────────────────────────┘          │
└─────────────────────────────────────────────────────────────────────┘

External Access:
  User Browser → http://localhost:3000 → Frontend Container
  API Requests → http://localhost:8000 → Backend Container
  Admin Panel → http://localhost:8000/admin → Backend Container
```

## Data Flow

### User Request Flow

```
1. User opens browser → http://localhost:3000
   │
   ├─→ Nginx (Frontend Container)
   │   └─→ Serves React SPA (index.html + assets)
   │
2. React app loads → Makes API request to http://localhost:8000/api
   │
   ├─→ Gunicorn (Backend Container)
   │   └─→ Django processes request
   │       │
   │       ├─→ Authentication (JWT)
   │       ├─→ Business Logic
   │       ├─→ Database Query
   │       │   │
   │       │   └─→ MySQL (Database Container)
   │       │       └─→ Returns data
   │       │
   │       └─→ Returns JSON response
   │
3. React app receives data → Updates UI
```

### File Upload Flow

```
1. User uploads file → Frontend
   │
   ├─→ POST request with file → Backend API
   │
   ├─→ Django processes upload
   │   │
   │   ├─→ Validates file (size, type)
   │   ├─→ Saves to media_volume
   │   └─→ Stores path in database
   │
2. File accessible at → http://localhost:8000/media/[path]
```

## Network Configuration

### Bridge Network: event_network

All containers communicate through this network using service names:

- **Frontend → Backend:** `http://backend:8000`
- **Backend → Database:** `mysql://db:3306`

### Port Mapping

| Service  | Internal Port | External Port | Protocol |
|----------|--------------|---------------|----------|
| Frontend | 80           | 3000          | HTTP     |
| Backend  | 8000         | 8000          | HTTP     |
| Database | 3306         | 3306          | TCP      |

## Volume Configuration

### Named Volumes (Persistent)

1. **mysql_data**
   - Purpose: Database storage
   - Persists: All database data
   - Backup: Critical - contains all data
   - Location: Docker managed

2. **static_volume**
   - Purpose: Django static files (CSS, JS, admin)
   - Persists: Collected static files
   - Backup: Not critical - can be regenerated
   - Location: Docker managed

3. **media_volume**
   - Purpose: User uploads (images, documents)
   - Persists: User-generated content
   - Backup: Important - contains user data
   - Location: Docker managed

### Bind Mounts (Development)

```yaml
./backend → /app (Backend container)
  - Enables hot-reload during development
  - Source code changes reflect immediately
```

## Container Startup Sequence

```
1. docker-compose up -d
   │
   ├─→ Creates network: event_network
   ├─→ Creates volumes: mysql_data, static_volume, media_volume
   │
2. Starts Database Container
   │
   ├─→ MySQL initialization
   ├─→ Creates database: event_management
   ├─→ Health check: mysqladmin ping
   │   └─→ ✅ Ready
   │
3. Starts Backend Container (waits for DB health check)
   │
   ├─→ Runs docker-entrypoint.sh
   │   ├─→ Waits for MySQL
   │   ├─→ Runs migrations
   │   ├─→ Collects static files
   │   ├─→ Creates superuser
   │   └─→ Starts Gunicorn
   │       └─→ ✅ Ready
   │
4. Starts Frontend Container
   │
   ├─→ Nginx serves React build
   └─→ ✅ Ready
```

## Build Process

### Backend Build

```dockerfile
1. Base: python:3.11-slim
2. Install system dependencies (gcc, mysql-client)
3. Copy requirements.txt
4. Install Python packages
5. Copy application code
6. Set up entrypoint script
7. Expose port 8000
```

**Result:** ~500MB image

### Frontend Build (Multi-stage)

```dockerfile
Stage 1: Build
1. Base: node:18-alpine
2. Copy package files
3. Install dependencies
4. Copy source code
5. Build React app (npm run build)

Stage 2: Production
1. Base: nginx:alpine
2. Copy nginx.conf
3. Copy build artifacts from Stage 1
4. Expose port 80
```

**Result:** ~25MB image (efficient!)

## Environment Variables

### Backend Container

```bash
# Django Settings
DEBUG=False
SECRET_KEY=your-secret-key
ALLOWED_HOSTS=localhost,127.0.0.1

# Database Connection
DB_NAME=event_management
DB_USER=eventuser
DB_PASSWORD=eventpassword
DB_HOST=db                    # Container name
DB_PORT=3306

# CORS
FRONTEND_URL=http://localhost:3000

# Optional Services
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
CLOUDINARY_CLOUD_NAME=
CLOUDINARY_API_KEY=
CLOUDINARY_API_SECRET=
```

### Frontend Container

```bash
# Built into React app during build
REACT_APP_API_URL=http://localhost:8000/api
REACT_APP_MEDIA_URL=http://localhost:8000/media
```

### Database Container

```bash
MYSQL_DATABASE=event_management
MYSQL_USER=eventuser
MYSQL_PASSWORD=eventpassword
MYSQL_ROOT_PASSWORD=rootpassword
```

## Health Checks

### Database Health Check

```yaml
healthcheck:
  test: ["CMD", "mysqladmin", "ping", "-h", "localhost"]
  interval: 10s
  timeout: 5s
  retries: 5
```

- Ensures MySQL is ready before backend starts
- Prevents connection errors during startup

## Security Considerations

### Network Isolation

- All containers in isolated bridge network
- No direct access between containers and host
- Only exposed ports accessible from host

### File Permissions

- Containers run as non-root where possible
- Volume permissions managed by Docker

### Environment Variables

- Sensitive data in .env file (not in docker-compose.yml)
- .env file excluded from version control
- Production: Use Docker secrets or external secret management

## Scaling Considerations

### Horizontal Scaling

```yaml
# Scale backend workers
docker-compose up -d --scale backend=3

# Requires:
# - Load balancer (nginx/traefik)
# - Shared database (already configured)
# - Shared media storage (consider S3/Cloudinary)
```

### Vertical Scaling

```yaml
# Add resource limits to docker-compose.yml
backend:
  deploy:
    resources:
      limits:
        cpus: '2'
        memory: 2G
      reservations:
        cpus: '1'
        memory: 1G
```

## Monitoring Points

### Logs

```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f backend

# Last N lines
docker-compose logs --tail=100 backend
```

### Resource Usage

```bash
# Real-time stats
docker stats

# Specific container
docker stats event_management_backend
```

### Health Status

```bash
# Service status
docker-compose ps

# Container inspection
docker inspect event_management_backend
```

## Backup and Recovery

### Backup Strategy

1. **Database (Critical)**
   ```bash
   docker-compose exec -T db mysqldump \
     -u eventuser -peventpassword event_management \
     > backup_$(date +%Y%m%d).sql
   ```

2. **Media Files (Important)**
   ```bash
   docker run --rm -v mysql_data:/data -v $(pwd):/backup \
     alpine tar czf /backup/media_backup.tar.gz /data
   ```

3. **Configuration Files**
   - .env file
   - docker-compose.yml
   - nginx.conf

### Recovery Strategy

1. **Restore Database**
   ```bash
   docker-compose exec -T db mysql \
     -u eventuser -peventpassword event_management \
     < backup_20260116.sql
   ```

2. **Restore Media Files**
   ```bash
   docker run --rm -v media_volume:/data -v $(pwd):/backup \
     alpine tar xzf /backup/media_backup.tar.gz -C /
   ```

## Performance Optimization

### Django/Gunicorn

- Workers: `2-4 x CPU cores` (currently 3)
- Timeout: 120 seconds (adjustable)
- Max requests: Consider adding for memory leak protection

### Nginx

- Gzip compression: Enabled
- Static caching: 1 year for assets
- Connection pooling: Default

### MySQL

- InnoDB buffer pool: 70% of available RAM
- Max connections: 151 (default)
- Query cache: Consider enabling

### Docker

- Use BuildKit for faster builds
- Multi-stage builds for smaller images
- Layer caching optimization

## Troubleshooting Guide

### Container won't start

```bash
# Check logs
docker-compose logs [service_name]

# Check for port conflicts
sudo lsof -i :[port]

# Rebuild
docker-compose up -d --build --force-recreate
```

### Cannot connect to database

```bash
# Check DB is running
docker-compose ps db

# Check health
docker inspect event_management_db --format='{{.State.Health.Status}}'

# Wait for healthy status
docker-compose up -d && docker-compose logs -f backend
```

### Static files not loading

```bash
# Collect static files
docker-compose exec backend python manage.py collectstatic --noinput

# Check volume
docker volume inspect event_management_static_volume

# Restart nginx
docker-compose restart frontend
```

## Maintenance Tasks

### Regular Updates

```bash
# Pull new code
git pull

# Rebuild and restart
docker-compose down
docker-compose up -d --build

# Run migrations
docker-compose exec backend python manage.py migrate
```

### Cleanup

```bash
# Remove unused containers
docker system prune

# Remove unused volumes
docker volume prune

# Remove unused images
docker image prune -a
```

### Database Maintenance

```bash
# Optimize tables
docker-compose exec db mysqlcheck -u root -p --optimize event_management

# Check tables
docker-compose exec db mysqlcheck -u root -p --check event_management
```
