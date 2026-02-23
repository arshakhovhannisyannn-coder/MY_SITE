#!/bin/bash

set -e

echo "Starting Django application..."

echo "Running migrations..."
python manage.py makemigrations --noinput || true
python manage.py migrate --noinput --fake-initial

echo "Collecting static files..."
python manage.py collectstatic --noinput --clear || true

echo "Creating superuser if not exists..."
python manage.py shell << END || true
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print('Superuser created: username=admin, password=admin123')
else:
    print('Superuser already exists')
END

echo "Creating service categories..."
python manage.py create_categories || true

echo "Starting server..."
exec "$@"
