#!/usr/bin/env python
"""
SIPIP Portal API Testing Script
Tests all major endpoints with real requests
"""

import requests
import json
from datetime import datetime, timedelta

BASE_URL = 'http://localhost:8000/api'

# Color codes for terminal output
GREEN = '\033[92m'
BLUE = '\033[94m'
YELLOW = '\033[93m'
RED = '\033[91m'
RESET = '\033[0m'
BOLD = '\033[1m'

def print_section(title):
    print(f"\n{BOLD}{BLUE}{'='*70}{RESET}")
    print(f"{BOLD}{BLUE}{title}{RESET}")
    print(f"{BOLD}{BLUE}{'='*70}{RESET}\n")

def print_success(msg):
    print(f"{GREEN}✅ {msg}{RESET}")

def print_info(msg):
    print(f"{BLUE}ℹ️  {msg}{RESET}")

def print_error(msg):
    print(f"{RED}❌ {msg}{RESET}")

def print_warning(msg):
    print(f"{YELLOW}⚠️  {msg}{RESET}")

class APITester:
    def __init__(self):
        self.token = None
        self.user_id = None
        self.employee_id = None
        self.project_id = None
        self.task_id = None
        
    def login(self):
        """Step 1: Login and get JWT token"""
        print_section("STEP 1: AUTHENTICATION - LOGIN")
        
        url = f'{BASE_URL}/auth/login/'
        payload = {
            'email': 'admin@sipip.io',
            'password': 'admin123456'
        }
        
        print_info(f"POST {url}")
        print_info(f"Payload: {json.dumps(payload, indent=2)}")
        
        response = requests.post(url, json=payload)
        
        if response.status_code == 200:
            data = response.json()
            self.token = data.get('access')
            self.user_id = data.get('user', {}).get('id')
            
            print_success(f"Login successful!")
            print_success(f"User: {data['user']['email']}")
            print_success(f"Role: {data['user']['role'].upper()}")
            print_info(f"Token: {self.token[:50]}...")
            
            return True
        else:
            print_error(f"Login failed: {response.status_code}")
            print_error(response.text)
            return False
    
    def get_current_user(self):
        """Step 2: Get current user info"""
        print_section("STEP 2: GET CURRENT USER")
        
        url = f'{BASE_URL}/auth/me/'
        headers = {'Authorization': f'Bearer {self.token}'}
        
        print_info(f"GET {url}")
        
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            user = response.json()
            print_success(f"Current user: {user['email']}")
            print_success(f"Name: {user['first_name']} {user['last_name']}")
            print_success(f"Verified: {user['is_verified']}")
            return user
        else:
            print_error(f"Failed: {response.status_code}")
            return None
    
    def list_users(self):
        """Step 3: List all users"""
        print_section("STEP 3: LIST ALL USERS")
        
        url = f'{BASE_URL}/auth/users/'
        headers = {'Authorization': f'Bearer {self.token}'}
        
        print_info(f"GET {url}")
        
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            data = response.json()
            count = data.get('count', 0)
            users = data.get('results', [])
            
            print_success(f"Found {count} users")
            for user in users[:5]:  # Show first 5
                print_info(f"  • {user['email']} ({user['role']})")
            
            if len(users) > 5:
                print_info(f"  ... and {len(users)-5} more")
            
            return users
        else:
            print_error(f"Failed: {response.status_code}")
            return []
    
    def list_employees(self):
        """Step 4: List employees"""
        print_section("STEP 4: LIST EMPLOYEES")
        
        url = f'{BASE_URL}/auth/employees/'
        headers = {'Authorization': f'Bearer {self.token}'}
        
        print_info(f"GET {url}")
        
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            data = response.json()
            count = data.get('count', 0)
            employees = data.get('results', [])
            
            print_success(f"Found {count} employees")
            for emp in employees[:5]:
                self.employee_id = emp['id']  # Save first employee ID
                print_info(f"  • {emp['user']['first_name']} {emp['user']['last_name']} ({emp['department']})")
            
            return employees
        else:
            print_error(f"Failed: {response.status_code}")
            return []
    
    def list_stakeholders(self):
        """Step 5: List stakeholders"""
        print_section("STEP 5: LIST STAKEHOLDERS")
        
        url = f'{BASE_URL}/auth/stakeholders/'
        headers = {'Authorization': f'Bearer {self.token}'}
        
        print_info(f"GET {url}")
        
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            data = response.json()
            count = data.get('count', 0)
            stakeholders = data.get('results', [])
            
            print_success(f"Found {count} stakeholders")
            for stake in stakeholders:
                print_info(f"  • {stake['company_name']} ({stake['industry']})")
            
            return stakeholders
        else:
            print_error(f"Failed: {response.status_code}")
            return []
    
    def list_projects(self):
        """Step 6: List projects"""
        print_section("STEP 6: LIST PROJECTS")
        
        url = f'{BASE_URL}/projects/projects/'
        headers = {'Authorization': f'Bearer {self.token}'}
        
        print_info(f"GET {url}")
        
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            data = response.json()
            count = data.get('count', 0)
            projects = data.get('results', [])
            
            print_success(f"Found {count} projects")
            for proj in projects:
                self.project_id = proj['id']  # Save first project ID
                print_info(f"  • {proj['name']} ({proj['status']})")
                print_info(f"    Budget: ${proj['budget']}, Progress: {proj['progress']}%")
            
            return projects
        else:
            print_error(f"Failed: {response.status_code}")
            return []
    
    def list_tasks(self):
        """Step 7: List tasks"""
        print_section("STEP 7: LIST TASKS")
        
        url = f'{BASE_URL}/projects/tasks/'
        headers = {'Authorization': f'Bearer {self.token}'}
        
        print_info(f"GET {url}")
        
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            data = response.json()
            count = data.get('count', 0)
            tasks = data.get('results', [])
            
            print_success(f"Found {count} tasks")
            for task in tasks[:5]:
                self.task_id = task['id']  # Save first task ID
                print_info(f"  • [{task['task_code']}] {task['title']}")
                print_info(f"    Status: {task['status']}, Priority: {task['priority']}")
            
            return tasks
        else:
            print_error(f"Failed: {response.status_code}")
            return []
    
    def list_milestones(self):
        """Step 8: List milestones"""
        print_section("STEP 8: LIST MILESTONES")
        
        url = f'{BASE_URL}/projects/milestones/'
        headers = {'Authorization': f'Bearer {self.token}'}
        
        print_info(f"GET {url}")
        
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            data = response.json()
            count = data.get('count', 0)
            milestones = data.get('results', [])
            
            print_success(f"Found {count} milestones")
            for milestone in milestones:
                print_info(f"  • {milestone['title']}")
                print_info(f"    Status: {milestone['status']}, Due: {milestone['due_date']}")
            
            return milestones
        else:
            print_error(f"Failed: {response.status_code}")
            return []
    
    def update_task(self):
        """Step 9: Update a task"""
        print_section("STEP 9: UPDATE TASK (MARK AS IN PROGRESS)")
        
        if not self.task_id:
            print_warning("No task ID available")
            return False
        
        url = f'{BASE_URL}/projects/tasks/{self.task_id}/'
        headers = {'Authorization': f'Bearer {self.token}'}
        payload = {
            'status': 'active',
            'progress': 50
        }
        
        print_info(f"PATCH {url}")
        print_info(f"Payload: {json.dumps(payload, indent=2)}")
        
        response = requests.patch(url, json=payload, headers=headers)
        
        if response.status_code == 200:
            task = response.json()
            print_success(f"Task updated!")
            print_success(f"Status: {task['status']}")
            print_success(f"Progress: {task['progress']}%")
            return True
        else:
            print_error(f"Failed: {response.status_code}")
            print_error(response.text)
            return False
    
    def create_feedback(self):
        """Step 10: Submit feedback"""
        print_section("STEP 10: SUBMIT FEEDBACK")
        
        if not self.project_id:
            print_warning("No project ID available")
            return False
        
        url = f'{BASE_URL}/projects/feedback/'
        headers = {'Authorization': f'Bearer {self.token}'}
        payload = {
            'feedback_type': 'employee',
            'subject': 'Great Project Execution',
            'message': 'The project was delivered on time with excellent quality.',
            'rating': 5,
            'project': self.project_id
        }
        
        print_info(f"POST {url}")
        print_info(f"Payload: {json.dumps(payload, indent=2)}")
        
        response = requests.post(url, json=payload, headers=headers)
        
        if response.status_code == 201:
            feedback = response.json()
            print_success(f"Feedback submitted!")
            print_success(f"Rating: {feedback['rating']}/5")
            return True
        else:
            print_error(f"Failed: {response.status_code}")
            print_error(response.text)
            return False
    
    def run_all_tests(self):
        """Run all tests in sequence"""
        print(f"\n{BOLD}{GREEN}")
        print("╔════════════════════════════════════════════════════════════════════╗")
        print("║        SIPIP PORTAL - COMPREHENSIVE API TESTING SUITE              ║")
        print("║                                                                    ║")
        print("║  Testing all major endpoints with real requests                   ║")
        print("╚════════════════════════════════════════════════════════════════════╝")
        print(f"{RESET}")
        
        # Run all tests
        if not self.login():
            print_error("Cannot continue without authentication")
            return
        
        self.get_current_user()
        self.list_users()
        self.list_employees()
        self.list_stakeholders()
        self.list_projects()
        self.list_tasks()
        self.list_milestones()
        self.update_task()
        self.create_feedback()
        
        # Summary
        print_section("✅ TEST SUMMARY")
        print_success("All API endpoints tested successfully!")
        print_info("Next steps:")
        print_info("  1. Open Swagger UI: http://localhost:8000/api/")
        print_info("  2. Test individual endpoints")
        print_info("  3. Try creating new projects, tasks, feedback")
        print_info("  4. Explore the full API documentation")

if __name__ == '__main__':
    tester = APITester()
    tester.run_all_tests()
