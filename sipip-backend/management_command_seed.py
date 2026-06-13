"""
Management command to populate database with sample data
Usage: python manage.py seed_data
"""
from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import datetime, timedelta
import random
import logging

from accounts.models import User, Employee, Stakeholder
from projects.models import Project, ProjectMember, Task, KPIMetric, Attendance, Feedback, Milestone
from analytics.models import ActivityLog

logger = logging.getLogger(__name__)


class Command(BaseCommand):
    help = 'Populate database with sample data for development and testing'

    def add_arguments(self, parser):
        parser.add_argument(
            '--delete',
            action='store_true',
            help='Delete existing data before seeding',
        )

    def handle(self, *args, **options):
        if options['delete']:
            self.delete_existing_data()
        
        self.stdout.write('Starting data seeding...')
        
        try:
            # Create users
            users = self.create_users()
            
            # Create employees
            employees = self.create_employees(users)
            
            # Create stakeholders
            stakeholders = self.create_stakeholders(users)
            
            # Create projects
            projects = self.create_projects(users, employees, stakeholders)
            
            # Add project members
            self.add_project_members(projects, employees)
            
            # Create tasks
            tasks = self.create_tasks(projects, employees, users)
            
            # Create KPI metrics
            self.create_kpi_metrics(employees)
            
            # Create attendance records
            self.create_attendance_records(employees)
            
            # Create feedback
            self.create_feedback(users, projects)
            
            # Create milestones
            self.create_milestones(projects)
            
            # Create activity logs
            self.create_activity_logs(users)
            
            self.stdout.write(self.style.SUCCESS('✓ Data seeding completed successfully!'))
        
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'✗ Error during seeding: {str(e)}'))
            logger.exception('Data seeding error')

    def delete_existing_data(self):
        """Delete existing data"""
        self.stdout.write('Deleting existing data...')
        ActivityLog.objects.all().delete()
        Feedback.objects.all().delete()
        Attendance.objects.all().delete()
        KPIMetric.objects.all().delete()
        Task.objects.all().delete()
        Milestone.objects.all().delete()
        ProjectMember.objects.all().delete()
        Project.objects.all().delete()
        Employee.objects.all().delete()
        Stakeholder.objects.all().delete()
        User.objects.all().delete()
        self.stdout.write('✓ Existing data deleted')

    def create_users(self):
        """Create sample users"""
        self.stdout.write('Creating users...')
        
        users_data = [
            {'email': 'admin@sipip.io', 'first': 'Alex', 'last': 'Morgan', 'role': 'admin', 'pass': 'Admin@2024'},
            {'email': 'john@sipip.io', 'first': 'John', 'last': 'Smith', 'role': 'employee', 'pass': 'Emp@2024'},
            {'email': 'sarah@sipip.io', 'first': 'Sarah', 'last': 'Lee', 'role': 'employee', 'pass': 'Emp@2024'},
            {'email': 'mike@sipip.io', 'first': 'Mike', 'last': 'Davis', 'role': 'employee', 'pass': 'Emp@2024'},
            {'email': 'priya@sipip.io', 'first': 'Priya', 'last': 'Patel', 'role': 'employee', 'pass': 'Emp@2024'},
            {'email': 'tom@sipip.io', 'first': 'Tom', 'last': 'Wilson', 'role': 'employee', 'pass': 'Emp@2024'},
            {'email': 'lisa@sipip.io', 'first': 'Lisa', 'last': 'Chen', 'role': 'employee', 'pass': 'Emp@2024'},
            {'email': 'client@sipip.io', 'first': 'Client', 'last': 'Manager', 'role': 'stakeholder', 'pass': 'Stake@2024'},
            {'email': 'fintech@sipip.io', 'first': 'Finance', 'last': 'Lead', 'role': 'stakeholder', 'pass': 'Stake@2024'},
        ]
        
        users = {}
        for user_data in users_data:
            user, created = User.objects.get_or_create(
                email=user_data['email'],
                defaults={
                    'first_name': user_data['first'],
                    'last_name': user_data['last'],
                    'role': user_data['role'],
                    'is_active': True,
                    'is_verified': True,
                }
            )
            if created:
                user.set_password(user_data['pass'])
                user.save()
            users[user_data['email']] = user
        
        self.stdout.write(f'✓ Created {len(users)} users')
        return users

    def create_employees(self, users):
        """Create employee profiles"""
        self.stdout.write('Creating employees...')
        
        emp_data = [
            {'user': 'john@sipip.io', 'emp_id': 'EMP001', 'dept': 'Engineering', 'desg': 'Sr. Developer', 'join': -1000},
            {'user': 'sarah@sipip.io', 'emp_id': 'EMP002', 'dept': 'Design', 'desg': 'UI/UX Lead', 'join': -800},
            {'user': 'mike@sipip.io', 'emp_id': 'EMP003', 'dept': 'DevOps', 'desg': 'Cloud Architect', 'join': -400},
            {'user': 'priya@sipip.io', 'emp_id': 'EMP004', 'dept': 'Data Science', 'desg': 'ML Engineer', 'join': -600},
            {'user': 'tom@sipip.io', 'emp_id': 'EMP005', 'dept': 'Engineering', 'desg': 'Backend Dev', 'join': -200},
            {'user': 'lisa@sipip.io', 'emp_id': 'EMP006', 'dept': 'QA', 'desg': 'QA Lead', 'join': -700},
        ]
        
        employees = {}
        for data in emp_data:
            emp, created = Employee.objects.get_or_create(
                employee_id=data['emp_id'],
                defaults={
                    'user': users[data['user']],
                    'department': data['dept'],
                    'designation': data['desg'],
                    'join_date': timezone.now().date() + timedelta(days=data['join']),
                    'phone': '+1-555-0100',
                    'salary': 80000.00,
                }
            )
            employees[data['emp_id']] = emp
        
        self.stdout.write(f'✓ Created {len(employees)} employees')
        return employees

    def create_stakeholders(self, users):
        """Create stakeholder profiles"""
        self.stdout.write('Creating stakeholders...')
        
        stakeholder_data = [
            {'user': 'client@sipip.io', 'company': 'DataSoft Corp', 'industry': 'Software'},
            {'user': 'fintech@sipip.io', 'company': 'FinTech Ltd', 'industry': 'Finance'},
        ]
        
        stakeholders = {}
        for data in stakeholder_data:
            stake, created = Stakeholder.objects.get_or_create(
                company_name=data['company'],
                defaults={
                    'user': users[data['user']],
                    'industry': data['industry'],
                    'contact_name': data['company'] + ' Manager',
                    'contract_value': 500000.00,
                }
            )
            stakeholders[data['company']] = stake
        
        self.stdout.write(f'✓ Created {len(stakeholders)} stakeholders')
        return stakeholders

    def create_projects(self, users, employees, stakeholders):
        """Create projects"""
        self.stdout.write('Creating projects...')
        
        projects_data = [
            {'name': 'ERP System Overhaul', 'client': 'DataSoft Corp', 'manager': 'EMP001', 'status': 'active', 'progress': 72, 'deadline': 90},
            {'name': 'Mobile Banking App', 'client': 'FinTech Ltd', 'manager': 'EMP002', 'status': 'active', 'progress': 45, 'deadline': 120},
            {'name': 'AI Analytics Dashboard', 'client': 'DataSoft Corp', 'manager': 'EMP001', 'status': 'completed', 'progress': 100, 'deadline': -50},
            {'name': 'Cloud Migration', 'client': None, 'manager': 'EMP002', 'status': 'pending', 'progress': 15, 'deadline': 180},
            {'name': 'CRM Integration', 'client': None, 'manager': 'EMP001', 'status': 'active', 'progress': 58, 'deadline': 150},
        ]
        
        projects = {}
        for data in projects_data:
            project = Project.objects.create(
                name=data['name'],
                description=f"Description for {data['name']}",
                client=stakeholders.get(data['client']),
                manager=employees.get(data['manager']),
                status=data['status'],
                progress=data['progress'],
                budget=500000.00,
                spent=300000.00,
                start_date=timezone.now().date() - timedelta(days=100),
                deadline=timezone.now().date() + timedelta(days=data['deadline']),
                created_by=users.get('admin@sipip.io'),
            )
            projects[data['name']] = project
        
        self.stdout.write(f'✓ Created {len(projects)} projects')
        return projects

    def add_project_members(self, projects, employees):
        """Add team members to projects"""
        self.stdout.write('Adding project members...')
        
        emp_list = list(employees.values())
        for project in projects.values():
            # Add random members to each project
            members = random.sample(emp_list, min(random.randint(2, 4), len(emp_list)))
            for emp in members:
                ProjectMember.objects.get_or_create(project=project, employee=emp)
        
        self.stdout.write('✓ Project members added')

    def create_tasks(self, projects, employees, users):
        """Create tasks"""
        self.stdout.write('Creating tasks...')
        
        task_count = 0
        for project in projects.values():
            for i in range(random.randint(5, 12)):
                Task.objects.create(
                    title=f"Task {i+1} for {project.name}",
                    description=f"Description for task {i+1}",
                    project=project,
                    assignee=random.choice(list(employees.values())),
                    priority=random.choice(['low', 'medium', 'high', 'critical']),
                    status=random.choice(['pending', 'active', 'review', 'completed']),
                    progress=random.randint(0, 100),
                    due_date=timezone.now().date() + timedelta(days=random.randint(10, 90)),
                    created_by=users.get('admin@sipip.io'),
                )
                task_count += 1
        
        self.stdout.write(f'✓ Created {task_count} tasks')
        return task_count

    def create_kpi_metrics(self, employees):
        """Create KPI metrics"""
        self.stdout.write('Creating KPI metrics...')
        
        periods = ['Q1', 'Q2', 'Q3', 'Q4']
        categories = ['Development', 'Design', 'DevOps', 'QA']
        metrics = ['Productivity', 'Quality', 'Communication', 'Reliability']
        
        kpi_count = 0
        for emp in employees.values():
            for period in periods:
                for metric_name in random.sample(metrics, 2):
                    KPIMetric.objects.create(
                        employee=emp,
                        period=period,
                        category=random.choice(categories),
                        metric_name=metric_name,
                        target_value=100.00,
                        actual_value=random.randint(60, 100),
                        weight=1.0,
                    )
                    kpi_count += 1
        
        self.stdout.write(f'✓ Created {kpi_count} KPI metrics')

    def create_attendance_records(self, employees):
        """Create attendance records"""
        self.stdout.write('Creating attendance records...')
        
        att_count = 0
        statuses = ['present', 'present', 'present', 'absent', 'wfh', 'half_day', 'leave']
        
        for emp in employees.values():
            for i in range(60):  # Last 60 days
                date = timezone.now().date() - timedelta(days=i)
                # Skip weekends
                if date.weekday() < 5:
                    Attendance.objects.create(
                        employee=emp,
                        date=date,
                        status=random.choice(statuses),
                        check_in=timezone.now().time(),
                        check_out=timezone.now().time(),
                    )
                    att_count += 1
        
        self.stdout.write(f'✓ Created {att_count} attendance records')

    def create_feedback(self, users, projects):
        """Create feedback records"""
        self.stdout.write('Creating feedback...')
        
        feedback_texts = [
            'Great work on this project!',
            'Could improve communication',
            'Excellent performance',
            'Needs better documentation',
            'Very satisfied with the delivery',
            'Some delays noticed',
            'Outstanding collaboration',
            'Area for improvement',
        ]
        
        feedback_count = 0
        for user in users.values():
            if user.role in ['employee', 'stakeholder']:
                for _ in range(random.randint(1, 3)):
                    Feedback.objects.create(
                        from_user=user,
                        feedback_type=user.role,
                        subject='Project Feedback',
                        message=random.choice(feedback_texts),
                        rating=random.randint(3, 5),
                        project=random.choice(list(projects.values())) if projects else None,
                    )
                    feedback_count += 1
        
        self.stdout.write(f'✓ Created {feedback_count} feedback records')

    def create_milestones(self, projects):
        """Create project milestones"""
        self.stdout.write('Creating milestones...')
        
        milestone_count = 0
        for project in projects.values():
            for i in range(random.randint(2, 4)):
                Milestone.objects.create(
                    project=project,
                    title=f"Milestone {i+1}: {project.name}",
                    status=random.choice(['upcoming', 'in_progress', 'completed']),
                    due_date=timezone.now().date() + timedelta(days=random.randint(10, 180)),
                )
                milestone_count += 1
        
        self.stdout.write(f'✓ Created {milestone_count} milestones')

    def create_activity_logs(self, users):
        """Create activity logs"""
        self.stdout.write('Creating activity logs...')
        
        actions = ['Login', 'Project Created', 'Task Updated', 'Feedback Submitted']
        
        log_count = 0
        for user in users.values():
            for _ in range(random.randint(2, 5)):
                ActivityLog.objects.create(
                    user=user,
                    action=random.choice(actions),
                    entity='Project',
                    entity_id='1',
                    ip_address='127.0.0.1',
                )
                log_count += 1
        
        self.stdout.write(f'✓ Created {log_count} activity logs')
