# Quick Start Guide - Docker on Linux

This is a simplified guide to get your Event Management Platform running on Linux with Docker in just a few commands.

## One-Time Setup (First Run)

```bash
# 1. Install Docker (if not already installed)
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# 2. Install Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

# 3. Optional: Add your user to docker group (to avoid using sudo)
sudo usermod -aG docker $USER
newgrp docker

# 4. Navigate to project directory
cd /path/to/Project
```

## Start the Application

```bash
# Option 1: Use the startup script (recommended)
chmod +x docker-start.sh
./docker-start.sh

# Option 2: Manual start
docker-compose up -d --build
```

That's it! The application will start with all services.

## Access the Application

- **Frontend:** http://localhost:3000
- **Backend API:** http://localhost:8000
- **Admin Panel:** http://localhost:8000/admin
  - Username: `admin`
  - Password: `admin123`

## Common Commands

```bash
# View logs
docker-compose logs -f

# Stop application
docker-compose down

# Restart application
docker-compose restart

# View running containers
docker-compose ps

# Access backend terminal
docker-compose exec backend bash

# Access database
docker-compose exec db mysql -u eventuser -peventpassword event_management
```

## Troubleshooting

### Services not starting?
```bash
# Check logs
docker-compose logs

# Restart everything
docker-compose down
docker-compose up -d --build
```

### Port already in use?
```bash
# Find and kill process on port 8000
sudo lsof -i :8000
sudo kill -9 [PID]

# Or change port in docker-compose.yml
```

### Database connection error?
```bash
# Wait a few seconds and restart backend
docker-compose restart backend
```

## Clean Uninstall

```bash
# Stop and remove everything (WARNING: deletes all data)
docker-compose down -v

# Remove Docker images
docker rmi event_management_backend event_management_frontend mysql:8.0
```

## For More Details

See [DOCKER_README.md](DOCKER_README.md) for comprehensive documentation.
