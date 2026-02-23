# Docker Deployment Checklist

Use this checklist to ensure your Event Management Platform is properly deployed.

## Pre-Deployment

### System Requirements
- [ ] Docker Engine 20.10+ installed
- [ ] Docker Compose 1.29+ installed
- [ ] Minimum 4GB RAM available
- [ ] Minimum 10GB disk space available
- [ ] Port 3000, 8000, and 3306 are free

### File Verification
- [ ] All Docker files present (see DOCKER_FILES_SUMMARY.md)
- [ ] backend/Dockerfile exists
- [ ] frontend/Dockerfile exists
- [ ] docker-compose.yml exists
- [ ] docker-entrypoint.sh is executable

## Initial Setup

### Configuration
- [ ] Copy .env.docker to .env
- [ ] Generate secure SECRET_KEY
  ```bash
  python3 -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'
  ```
- [ ] Update SECRET_KEY in .env file
- [ ] Review MySQL credentials in docker-compose.yml
- [ ] Update ALLOWED_HOSTS if deploying to domain
- [ ] Configure email settings (optional)
- [ ] Add Cloudinary credentials (optional)

### Build and Start
- [ ] Run `docker-compose build` (or `make build`)
- [ ] Run `docker-compose up -d` (or `make up`)
- [ ] Wait for all services to start (1-2 minutes)
- [ ] Check logs: `docker-compose logs -f`
- [ ] Verify all containers are running: `docker-compose ps`

## Post-Deployment Verification

### Service Health Checks
- [ ] Frontend accessible at http://localhost:3000
- [ ] Backend API accessible at http://localhost:8000
- [ ] Admin panel accessible at http://localhost:8000/admin
- [ ] Database connection working
- [ ] All containers show "Up" status

### Initial Login
- [ ] Log in to admin panel
  - Username: admin
  - Password: admin123
- [ ] **CRITICAL:** Change admin password immediately
- [ ] Verify admin panel functionality

### Functionality Tests
- [ ] User registration works
- [ ] User login works
- [ ] Create a test service provider profile
- [ ] Create a test service listing
- [ ] Upload an image
- [ ] Create a test booking
- [ ] Test search and filter
- [ ] Test messaging system
- [ ] Verify email notifications (if configured)

## Security Hardening

### Critical Security Items
- [ ] ✅ Changed default admin password
- [ ] ✅ Generated new SECRET_KEY
- [ ] ✅ Set DEBUG=False in production
- [ ] ✅ Updated MySQL credentials from defaults
- [ ] ✅ Configured ALLOWED_HOSTS properly
- [ ] ✅ Reviewed all environment variables

### Production Security (if applicable)
- [ ] SSL/HTTPS configured
- [ ] Firewall rules configured
- [ ] Regular backup schedule set up
- [ ] Monitoring/alerting configured
- [ ] Log rotation configured
- [ ] Rate limiting enabled
- [ ] CORS properly configured

## Production Deployment (Optional)

### Domain Configuration
- [ ] Domain DNS configured
- [ ] SSL certificate obtained
- [ ] Reverse proxy configured (nginx/traefik)
- [ ] Update FRONTEND_URL in backend .env
- [ ] Update ALLOWED_HOSTS with domain
- [ ] Update REACT_APP_API_URL with domain

### Performance Optimization
- [ ] Increase Gunicorn workers if needed
- [ ] Configure Redis for caching (optional)
- [ ] Set up CDN for static files (optional)
- [ ] Configure database connection pooling
- [ ] Enable database query optimization

### Monitoring
- [ ] Log aggregation configured
- [ ] Uptime monitoring set up
- [ ] Error tracking configured (Sentry, etc.)
- [ ] Performance monitoring enabled
- [ ] Backup verification scheduled

## Backup Strategy

### Initial Backup
- [ ] Create initial database backup
  ```bash
  make backup
  # or
  docker-compose exec -T db mysqldump -u eventuser -peventpassword event_management > backup.sql
  ```
- [ ] Backup media files
  ```bash
  tar -czf media_backup.tar.gz backend/media/
  ```
- [ ] Store backups in secure location

### Automated Backups
- [ ] Set up cron job for daily backups
- [ ] Test backup restoration procedure
- [ ] Configure backup retention policy
- [ ] Set up off-site backup storage

## Maintenance

### Regular Tasks
- [ ] Monitor disk space
- [ ] Review logs regularly
- [ ] Update dependencies periodically
- [ ] Review security advisories
- [ ] Test backup restoration

### Useful Commands
```bash
# View logs
make logs

# Restart services
make restart

# Access backend shell
make backend-shell

# Run migrations
make migrate

# Create backup
make backup

# Check status
make status
```

## Troubleshooting

### Common Issues Checklist
- [ ] All containers running: `docker-compose ps`
- [ ] No port conflicts: `sudo lsof -i :8000`
- [ ] Sufficient disk space: `df -h`
- [ ] Database connection working
- [ ] Environment variables loaded
- [ ] Migrations applied: `make migrate`

### Debug Steps
1. [ ] Check all container logs
2. [ ] Verify network connectivity
3. [ ] Check database connection
4. [ ] Review environment variables
5. [ ] Verify file permissions
6. [ ] Check for port conflicts

## Documentation

### Files to Review
- [ ] README.md - Project overview
- [ ] DOCKER_README.md - Comprehensive Docker guide
- [ ] DOCKER_QUICK_START.md - Quick reference
- [ ] DOCKER_FILES_SUMMARY.md - File descriptions

## Support Resources

### Getting Help
- [ ] Review documentation in this repository
- [ ] Check Docker logs for errors
- [ ] Review Django/React documentation
- [ ] Check project issue tracker

## Sign-Off

### Development Environment
- [ ] All services running
- [ ] Admin access working
- [ ] Basic functionality tested
- [ ] Ready for development

### Production Environment
- [ ] All security items completed
- [ ] SSL/HTTPS configured
- [ ] Backups configured
- [ ] Monitoring configured
- [ ] Documentation updated
- [ ] Team trained on deployment

---

**Deployment Date:** _________________

**Deployed By:** _________________

**Environment:** [ ] Development  [ ] Staging  [ ] Production

**Notes:**
_________________________________________________________________
_________________________________________________________________
_________________________________________________________________

## Quick Reference Card

```
START:    make up          or  docker-compose up -d
STOP:     make down        or  docker-compose down
LOGS:     make logs        or  docker-compose logs -f
RESTART:  make restart     or  docker-compose restart
STATUS:   make status      or  docker-compose ps

Frontend:    http://localhost:3000
Backend:     http://localhost:8000
Admin:       http://localhost:8000/admin
```
