import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sipip_portal.settings')
django.setup()

from accounts.models import User
from projects.models import Project, Task

total_users = User.objects.count()
admin_exists = User.objects.filter(email='admin@sipip.io').exists()
total_projects = Project.objects.count()
total_tasks = Task.objects.count()

print("✅ DATABASE VERIFICATION")
print(f"   Total Users: {total_users}")
print(f"   Admin exists: {admin_exists}")
print(f"   Total Projects: {total_projects}")
print(f"   Total Tasks: {total_tasks}")
print("✅ Database connection successful!")
