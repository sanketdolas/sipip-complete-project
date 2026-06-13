import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sipip_portal.settings')
django.setup()

from accounts.models import User, Employee, Stakeholder
from projects.models import Project, Task, Milestone
from datetime import datetime, timedelta

print("=" * 70)
print("🚀 CREATING TEST DATA DIRECTLY IN DATABASE")
print("=" * 70)

# 1. CREATE EMPLOYEES
print("\n1️⃣ CREATING EMPLOYEES...")
employees_to_create = [
    ('john.doe@sipip.io', 'John', 'Doe', 'EMP001', 'Engineering', 'Senior Developer'),
    ('jane.smith@sipip.io', 'Jane', 'Smith', 'EMP002', 'Product', 'Product Manager'),
    ('mike.johnson@sipip.io', 'Mike', 'Johnson', 'EMP003', 'Engineering', 'Junior Developer'),
]

created_count = 0
employee_list = []
for email, first, last, emp_id, dept, designation in employees_to_create:
    user, created = User.objects.get_or_create(
        email=email,
        defaults={
            'first_name': first,
            'last_name': last,
            'role': 'employee',
            'is_active': True,
            'is_verified': True,
        }
    )
    
    if created:
        user.set_password('emp123456')
        user.save()
        print(f"   ✅ User created: {email}")
    
    # Create or update employee profile
    emp, emp_created = Employee.objects.update_or_create(
        user=user,
        defaults={
            'employee_id': emp_id,
            'department': dept,
            'designation': designation,
            'join_date': datetime.now().date(),
        }
    )
    
    employee_list.append(emp)
    if emp_created or created:
        print(f"   ✅ Employee: {first} {last} ({dept}/{designation})")
        created_count += 1

# 2. CREATE STAKEHOLDERS
print("\n2️⃣ CREATING STAKEHOLDERS...")
stakeholders_to_create = [
    ('client1@techcorp.io', 'Alice', 'Johnson', 'TechCorp Inc.', 'Technology'),
    ('client2@innovate.io', 'Bob', 'Wilson', 'Innovate Solutions', 'Consulting'),
]

stake_count = 0
stakeholder_list = []
for email, first, last, company, industry in stakeholders_to_create:
    user, created = User.objects.get_or_create(
        email=email,
        defaults={
            'first_name': first,
            'last_name': last,
            'role': 'stakeholder',
            'is_active': True,
            'is_verified': True,
        }
    )
    
    if created:
        user.set_password('stake123456')
        user.save()
        print(f"   ✅ User created: {email}")
    
    # Create or update stakeholder profile
    stake, stake_created = Stakeholder.objects.update_or_create(
        user=user,
        defaults={
            'company_name': company,
            'industry': industry,
            'contact_email': email,
        }
    )
    
    stakeholder_list.append(stake)
    if stake_created or created:
        print(f"   ✅ Stakeholder: {company} ({industry})")
        stake_count += 1

# 3. CREATE PROJECTS
print("\n3️⃣ CREATING PROJECTS...")
admin_user = User.objects.filter(email='admin@sipip.io').first()

projects_to_create = [
    {
        'name': 'AI Analytics Platform',
        'description': 'Build AI-powered analytics for real-time insights and reporting',
        'status': 'active',
        'priority': 'high',
        'start_date': datetime.now().date(),
        'deadline': (datetime.now() + timedelta(days=90)).date(),
        'budget': 50000.00,
        'manager': employee_list[0] if employee_list else None,
        'client': stakeholder_list[0] if stakeholder_list else None,
    },
    {
        'name': 'Mobile App Development',
        'description': 'Develop native iOS and Android applications with modern UI/UX',
        'status': 'planning',
        'priority': 'medium',
        'start_date': (datetime.now() + timedelta(days=7)).date(),
        'deadline': (datetime.now() + timedelta(days=120)).date(),
        'budget': 75000.00,
        'manager': employee_list[1] if len(employee_list) > 1 else None,
        'client': stakeholder_list[1] if len(stakeholder_list) > 1 else None,
    },
    {
        'name': 'Cloud Infrastructure Migration',
        'description': 'Migrate legacy systems to AWS cloud infrastructure',
        'status': 'active',
        'priority': 'critical',
        'start_date': (datetime.now() - timedelta(days=30)).date(),
        'deadline': (datetime.now() + timedelta(days=60)).date(),
        'budget': 100000.00,
        'manager': employee_list[2] if len(employee_list) > 2 else None,
        'client': stakeholder_list[0] if stakeholder_list else None,
    },
]

proj_count = 0
project_list = []
for proj_data in projects_to_create:
    proj_data['created_by'] = admin_user
    proj, created = Project.objects.get_or_create(
        name=proj_data['name'],
        defaults=proj_data
    )
    
    project_list.append(proj)
    if created:
        print(f"   ✅ Project: {proj_data['name']} ({proj_data['status'].upper()})")
        print(f"      Budget: ${proj_data['budget']:,.2f}")
        proj_count += 1

# 4. CREATE TASKS
print("\n4️⃣ CREATING TASKS...")
if project_list and employee_list:
    task_count = 0
    for idx, project in enumerate(project_list[:2]):
        for i in range(3):
            task_data = {
                'project': project,
                'title': f'Task {i+1}: {project.name}',
                'description': f'Subtask for {project.name}',
                'assignee': employee_list[i % len(employee_list)],
                'status': 'pending' if i == 0 else 'active' if i == 1 else 'completed',
                'priority': 'high' if i == 0 else 'medium',
                'due_date': (datetime.now() + timedelta(days=14 + i*7)).date(),
                'created_by': admin_user,
            }
            
            task, created = Task.objects.get_or_create(
                project=project,
                title=task_data['title'],
                defaults=task_data
            )
            
            if created:
                print(f"   ✅ Task: {task.title} (Priority: {task_data['priority'].upper()})")
                task_count += 1

# 5. CREATE MILESTONES
print("\n5️⃣ CREATING MILESTONES...")
if project_list:
    milestone_count = 0
    for project in project_list:
        milestone_data = {
            'project': project,
            'title': f'Phase 1: {project.name}',
            'description': f'First phase of {project.name}',
            'status': 'in_progress',
            'due_date': (datetime.now() + timedelta(days=30)).date(),
        }
        
        milestone, created = Milestone.objects.get_or_create(
            project=project,
            title=milestone_data['title'],
            defaults=milestone_data
        )
        
        if created:
            print(f"   ✅ Milestone: {milestone_data['title']}")
            milestone_count += 1

print("\n" + "=" * 70)
print("✅ TEST DATA CREATION COMPLETE!")
print("=" * 70)

# Summary
print("\n📊 SUMMARY:")
total_users = User.objects.count()
total_employees = Employee.objects.count()
total_stakeholders = Stakeholder.objects.count()
total_projects = Project.objects.count()
total_tasks = Task.objects.count()
total_milestones = Milestone.objects.count()

print(f"\n   📱 Users: {total_users}")
print(f"   👥 Employees: {total_employees}")
print(f"   🤝 Stakeholders: {total_stakeholders}")
print(f"   📋 Projects: {total_projects}")
print(f"   ✓ Tasks: {total_tasks}")
print(f"   🎯 Milestones: {total_milestones}")

print("\n🔑 TEST CREDENTIALS:")
print("   👨‍💼 Admin: admin@sipip.io / admin123456")
print("   👨‍💻 Employee: john.doe@sipip.io / emp123456")
print("   👨‍💼 Stakeholder: client1@techcorp.io / stake123456")

print("\n📍 NEXT STEPS:")
print("   1. Open Admin: http://localhost:8000/admin/")
print("   2. Login with admin credentials")
print("   3. Browse: Users → Employees → Stakeholders → Projects → Tasks")
print("   4. Or use Swagger API: http://localhost:8000/api/")
