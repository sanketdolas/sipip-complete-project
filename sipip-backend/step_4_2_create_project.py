import requests
import json
from datetime import datetime, timedelta

print("=" * 70)
print("PHASE 4.2: CREATE A NEW PROJECT (CRUD - CREATE)")
print("=" * 70)

with open('/tmp/api_token.txt', 'r') as f:
    token = f.read().strip()

url = "http://localhost:8000/api/projects/projects/"
headers = {"Authorization": f"Bearer {token}"}

# Prepare new project data
new_project = {
    "name": "API Testing - New Mobile Platform",
    "description": "A brand new project created via API testing",
    "status": "planning",
    "priority": "high",
    "budget": 120000.00,
    "start_date": datetime.now().strftime('%Y-%m-%d'),
    "deadline": (datetime.now() + timedelta(days=180)).strftime('%Y-%m-%d'),
}

print(f"\n📤 SENDING CREATE REQUEST")
print(f"Method: POST")
print(f"URL: {url}")
print(f"New Project Data:")
print(json.dumps(new_project, indent=2))

response = requests.post(url, json=new_project, headers=headers)

if response.status_code == 201:
    print(f"\n✅ PROJECT CREATED SUCCESSFULLY!")
    project = response.json()
    print(f"\nNew Project Details:")
    print(f"  • ID: {project['id']}")
    print(f"  • Name: {project['name']}")
    print(f"  • Status: {project['status']}")
    print(f"  • Budget: ${float(project['budget']):,.2f}")
    print(f"  • Created at: {project['created_at']}")
    
    print(f"\n💡 WHAT YOU LEARNED:")
    print(f"  • How to use POST to create new resources")
    print(f"  • Status code 201 means Created")
    print(f"  • Response includes the new resource with ID")
    
    # Save project ID for next step
    with open('/tmp/new_project_id.txt', 'w') as f:
        f.write(project['id'])
    
    print(f"\n✅ New project ID saved!")
    
else:
    print(f"❌ Creation failed: {response.status_code}")
    print(response.text)

print("\n" + "=" * 70)
