import requests
import json
from datetime import datetime, timedelta

BASE_URL = 'http://localhost:8000/api'

# Read token
with open('/tmp/token.txt', 'r') as f:
    token = f.read().strip()

headers = {
    'Authorization': f'Bearer {token}',
    'Content-Type': 'application/json'
}

print("=" * 60)
print("🚀 CREATING TEST DATA VIA API")
print("=" * 60)

# 1. CREATE EMPLOYEES
print("\n1️⃣ CREATING EMPLOYEES...")
employees_data = [
    {
        'email': 'john.doe@sipip.io',
        'first_name': 'John',
        'last_name': 'Doe',
        'password': 'emp123456'
    },
    {
        'email': 'jane.smith@sipip.io',
        'first_name': 'Jane',
        'last_name': 'Smith',
        'password': 'emp123456'
    }
]

created_employees = []
for emp_data in employees_data:
    response = requests.post(f'{BASE_URL}/auth/register/', json=emp_data)
    if response.status_code == 201:
        user_data = response.json()
        created_employees.append(user_data)
        print(f"   ✅ Created: {emp_data['email']}")
    else:
        print(f"   ⚠️ {emp_data['email']}: {response.status_code}")

# 2. CREATE STAKEHOLDERS
print("\n2️⃣ CREATING STAKEHOLDERS...")
stakeholders_data = [
    {
        'email': 'client1@techcorp.io',
        'first_name': 'Alice',
        'last_name': 'Johnson',
        'password': 'stake123456'
    },
    {
        'email': 'client2@innovate.io',
        'first_name': 'Bob',
        'last_name': 'Wilson',
        'password': 'stake123456'
    }
]

for stake_data in stakeholders_data:
    response = requests.post(f'{BASE_URL}/auth/register/', json=stake_data)
    if response.status_code == 201:
        print(f"   ✅ Created: {stake_data['email']}")
    else:
        print(f"   ⚠️ {stake_data['email']}: {response.status_code}")

# 3. CREATE PROJECTS
print("\n3️⃣ CREATING PROJECTS...")
projects_data = [
    {
        'name': 'AI Analytics Platform',
        'description': 'Build AI-powered analytics for real-time insights',
        'status': 'in_progress',
        'start_date': datetime.now().strftime('%Y-%m-%d'),
        'end_date': (datetime.now() + timedelta(days=90)).strftime('%Y-%m-%d'),
        'budget': 50000
    },
    {
        'name': 'Mobile App Development',
        'description': 'Develop mobile app for iOS and Android',
        'status': 'planning',
        'start_date': (datetime.now() + timedelta(days=7)).strftime('%Y-%m-%d'),
        'end_date': (datetime.now() + timedelta(days=120)).strftime('%Y-%m-%d'),
        'budget': 75000
    },
    {
        'name': 'Data Migration Project',
        'description': 'Migrate legacy systems to cloud infrastructure',
        'status': 'in_progress',
        'start_date': (datetime.now() - timedelta(days=30)).strftime('%Y-%m-%d'),
        'end_date': (datetime.now() + timedelta(days=60)).strftime('%Y-%m-%d'),
        'budget': 100000
    }
]

for proj_data in projects_data:
    response = requests.post(f'{BASE_URL}/projects/', json=proj_data, headers=headers)
    if response.status_code == 201:
        print(f"   ✅ Created: {proj_data['name']}")
    else:
        print(f"   ⚠️ {proj_data['name']}: {response.status_code}")
        if response.text:
            print(f"      Error: {response.text[:200]}")

print("\n" + "=" * 60)
print("✅ TEST DATA CREATION COMPLETE!")
print("=" * 60)
print("\n📊 Summary:")
print(f"   • Employees created: {len(employees_data)}")
print(f"   • Stakeholders created: {len(stakeholders_data)}")
print(f"   • Projects created: {len(projects_data)}")
print("\n🔑 Test Credentials:")
print("   Admin: admin@sipip.io / admin123456")
print("   Employee: testuser@sipip.io / testpass123")
print("   Employee: john.doe@sipip.io / emp123456")
print("   Stakeholder: client1@techcorp.io / stake123456")
