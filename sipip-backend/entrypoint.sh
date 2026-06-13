#!/bin/bash
set -e

# Wait for database
sleep 15

# Create migrations for all apps
python manage.py makemigrations accounts projects analytics reports

# Run migrations
python manage.py migrate

# Create superuser (non-interactively)
python manage.py shell << END
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(email='admin@sipip.io').exists():
    User.objects.create_superuser(
        email='admin@sipip.io',
        password='admin123456',
        first_name='Admin',
        last_name='User'
    )
    print("Superuser created: admin@sipip.io")
else:
    print("Superuser already exists")
END

# Collect static files
python manage.py collectstatic --noinput

# Start gunicorn
gunicorn --bind 0.0.0.0:8000 --workers 4 sipip_portal.wsgi:application
