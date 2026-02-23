# Event Management Platform - Docker Makefile
# Simple commands for managing the Docker environment

.PHONY: help build up down restart logs status clean backend-shell db-shell migrate createsuperuser collectstatic backup

help:
	@echo "Event Management Platform - Docker Commands"
	@echo ""
	@echo "Available commands:"
	@echo "  make build          - Build all Docker images"
	@echo "  make up             - Start all services"
	@echo "  make down           - Stop all services"
	@echo "  make restart        - Restart all services"
	@echo "  make logs           - View logs (all services)"
	@echo "  make status         - Show status of all services"
	@echo "  make clean          - Stop and remove all containers and volumes"
	@echo ""
	@echo "Backend commands:"
	@echo "  make backend-shell  - Access backend container shell"
	@echo "  make migrate        - Run Django migrations"
	@echo "  make createsuperuser - Create Django superuser"
	@echo "  make collectstatic  - Collect static files"
	@echo ""
	@echo "Database commands:"
	@echo "  make db-shell       - Access MySQL shell"
	@echo "  make backup         - Backup database"
	@echo ""

build:
	@echo "Building Docker images..."
	docker-compose build

up:
	@echo "Starting services..."
	docker-compose up -d
	@echo ""
	@echo "✅ Services started!"
	@echo "Frontend:    http://localhost:3000"
	@echo "Backend API: http://localhost:8000"
	@echo "Admin Panel: http://localhost:8000/admin"

down:
	@echo "Stopping services..."
	docker-compose down
	@echo "✅ Services stopped!"

restart:
	@echo "Restarting services..."
	docker-compose restart
	@echo "✅ Services restarted!"

logs:
	docker-compose logs -f

status:
	docker-compose ps

clean:
	@echo "⚠️  This will remove all containers and volumes!"
	@read -p "Are you sure? [y/N] " -n 1 -r; \
	echo; \
	if [[ $$REPLY =~ ^[Yy]$$ ]]; then \
		docker-compose down -v; \
		echo "✅ Cleanup complete!"; \
	else \
		echo "Cancelled."; \
	fi

backend-shell:
	docker-compose exec backend bash

db-shell:
	docker-compose exec db mysql -u eventuser -peventpassword event_management

migrate:
	@echo "Running migrations..."
	docker-compose exec backend python manage.py migrate

createsuperuser:
	docker-compose exec backend python manage.py createsuperuser

collectstatic:
	docker-compose exec backend python manage.py collectstatic --noinput

backup:
	@echo "Creating backup..."
	@mkdir -p backups
	docker-compose exec -T db mysqldump -u eventuser -peventpassword event_management > backups/backup_$$(date +%Y%m%d_%H%M%S).sql
	@echo "✅ Backup created in backups/ directory"
