#!/bin/bash
# Script to reset database and run migrations
# Run this on your host machine (not in Docker)

echo "=========================================="
echo "Database Reset and Migration Script"
echo "=========================================="
echo ""

# Reset the database using MySQL
echo "Step 1: Resetting MySQL database..."
mysql -u root -proot << 'EOSQL'
DROP DATABASE IF EXISTS event_management;
CREATE DATABASE event_management CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
SHOW DATABASES LIKE 'event_management';
EOSQL

if [ $? -eq 0 ]; then
    echo "✅ Database reset successful!"
else
    echo "❌ Database reset failed. Make sure MySQL is running."
    exit 1
fi

echo ""
echo "Step 2: Running Django migrations..."
docker-compose exec backend python manage.py migrate

if [ $? -eq 0 ]; then
    echo "✅ Migrations applied successfully!"
else
    echo "❌ Migrations failed."
    exit 1
fi

echo ""
echo "Step 3: Creating superuser..."
docker-compose exec backend python manage.py shell << 'EOPY'
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print('✅ Superuser created: admin/admin123')
else:
    print('ℹ️  Superuser already exists')
EOPY

echo ""
echo "=========================================="
echo "Setup complete!"
echo "=========================================="
echo ""
echo "You can now:"
echo "  - Access frontend: http://localhost:3000"
echo "  - Access admin: http://localhost:8000/admin"
echo "  - Login with: admin / admin123"
echo ""
