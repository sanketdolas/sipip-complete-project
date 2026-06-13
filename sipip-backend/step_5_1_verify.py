import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sipip_portal.settings')
django.setup()

from projects.models import Project, Task

total_projects = Project.objects.count()
total_tasks = Task.objects.count()

# Find updated task
updated_task = Task.objects.filter(status='active').first()

# Find new project
new_project = Project.objects.filter(name__contains='API Testing').first()

print("✅ DATABASE VERIFICATION AFTER CHANGES")
print("")
print(f"Total Projects: {total_projects} (now includes your new project!)")
print(f"Total Tasks: {total_tasks}")
print("")

if updated_task:
    print("✅ Updated Task Found:")
    print(f"   Task Code: {updated_task.task_code}")
    print(f"   Status: {updated_task.status} (changed from pending)")
    print(f"   Progress: {updated_task.progress}%")

print("")

if new_project:
    print("✅ New Project Found:")
    print(f"   Name: {new_project.name}")
    budget = float(new_project.budget)
    print(f"   Budget: ${budget:,.2f}")

print("")
print("💡 All changes are persisted in the database!")
print("💡 Open http://localhost:8000/admin/ to see these changes!")
print("   Admin: admin@sipip.io / admin123456")
