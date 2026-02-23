#!/bin/bash

# Event Management Platform - Docker Startup Script
# This script helps you easily start the application with Docker

set -e

echo "=========================================="
echo "Event Management Platform - Docker Setup"
echo "=========================================="
echo ""

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "Error: Docker is not installed!"
    echo "Please install Docker first: https://docs.docker.com/get-docker/"
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "Error: Docker Compose is not installed!"
    echo "Please install Docker Compose first: https://docs.docker.com/compose/install/"
    exit 1
fi

# Check if .env file exists, if not create from template
if [ ! -f .env ]; then
    echo "Creating .env file from template..."
    cp .env.docker .env
    echo "⚠️  Please edit .env file and update the SECRET_KEY before production use!"
    echo ""
fi

# Ask user what to do
echo "What would you like to do?"
echo "1) Start the application (build and run)"
echo "2) Stop the application"
echo "3) View logs"
echo "4) Restart the application"
echo "5) Clean up (remove containers and volumes)"
echo "6) Access backend shell"
echo "7) Access database shell"
echo ""
read -p "Enter your choice (1-7): " choice

case $choice in
    1)
        echo ""
        echo "Building and starting services..."
        docker-compose up -d --build
        echo ""
        echo "✅ Application started successfully!"
        echo ""
        echo "Access the application:"
        echo "  Frontend:    http://localhost:3000"
        echo "  Backend API: http://localhost:8000"
        echo "  Admin Panel: http://localhost:8000/admin"
        echo ""
        echo "Default admin credentials:"
        echo "  Username: admin"
        echo "  Password: admin123"
        echo ""
        echo "⚠️  Remember to change the admin password after first login!"
        echo ""
        echo "To view logs, run: docker-compose logs -f"
        ;;
    2)
        echo ""
        echo "Stopping services..."
        docker-compose down
        echo "✅ Services stopped successfully!"
        ;;
    3)
        echo ""
        echo "Showing logs (Press Ctrl+C to exit)..."
        docker-compose logs -f
        ;;
    4)
        echo ""
        echo "Restarting services..."
        docker-compose restart
        echo "✅ Services restarted successfully!"
        ;;
    5)
        echo ""
        read -p "⚠️  This will delete all data! Are you sure? (yes/no): " confirm
        if [ "$confirm" = "yes" ]; then
            echo "Removing containers and volumes..."
            docker-compose down -v
            echo "✅ Cleanup completed!"
        else
            echo "Cleanup cancelled."
        fi
        ;;
    6)
        echo ""
        echo "Accessing backend shell..."
        docker-compose exec backend bash
        ;;
    7)
        echo ""
        echo "Accessing database shell..."
        docker-compose exec db mysql -u eventuser -peventpassword event_management
        ;;
    *)
        echo "Invalid choice!"
        exit 1
        ;;
esac
