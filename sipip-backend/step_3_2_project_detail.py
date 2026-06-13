import requests
import json

print("=" * 70)
print("PHASE 3.2: GET DETAILS OF SPECIFIC PROJECT")
print("=" * 70)

with open('/tmp/api_token.txt', 'r') as f:
    token = f.read().strip()

with open('/tmp/first_project_id.txt', 'r') as f:
    project_id = f.read().strip()

url = f"http://localhost:8000/api/projects/projects/{project_id}/"
headers = {"Authorization": f"Bearer {token}"}

print(f"\n📤 REQUEST")
print(f"Method: GET")
print(f"URL: {url}")

response = requests.get(url, headers=headers)

if response.status_code == 200:
    project = response.json()
    
    print(f"\n✅ SUCCESS!")
    print(f"\n📋 PROJECT DETAILS:")
    print(f"  Name: {project['name']}")
    print(f"  ID: {project['id']}")
    print(f"  Status: {project['status']}")
    print(f"  Priority: {project['priority']}")
    print(f"  Description: {project['description']}")
    print(f"  Budget: ${float(project['budget']):,.2f}")
    print(f"  Spent: ${float(project['spent']):,.2f}")
    print(f"  Progress: {project['progress']}%")
    print(f"  Start Date: {project['start_date']}")
    print(f"  Deadline: {project['deadline']}")
    
    if project['manager']:
        print(f"  Manager: {project['manager']}")
    if project['client']:
        print(f"  Client: {project['client']}")
    
    print(f"\n💡 WHAT YOU LEARNED:")
    print(f"  • How to get a specific resource by ID")
    print(f"  • The complete project details structure")
    print(f"  • Relationships (manager, client)")
    
else:
    print(f"❌ Failed: {response.status_code}")
    print(response.text)

print("\n" + "=" * 70)
