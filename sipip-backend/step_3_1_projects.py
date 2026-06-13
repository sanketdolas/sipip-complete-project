import requests
import json

print("=" * 70)
print("PHASE 3.1: LIST ALL PROJECTS")
print("=" * 70)

with open('/tmp/api_token.txt', 'r') as f:
    token = f.read().strip()

url = "http://localhost:8000/api/projects/projects/"
headers = {"Authorization": f"Bearer {token}"}

print(f"\n📤 REQUEST")
print(f"Method: GET")
print(f"URL: {url}")

response = requests.get(url, headers=headers)

if response.status_code == 200:
    data = response.json()
    projects = data.get('results', [])
    
    print(f"\n✅ SUCCESS!")
    print(f"Total Projects: {len(projects)}")
    
    print(f"\n📋 PROJECTS LIST:")
    for i, project in enumerate(projects, 1):
        print(f"\n  {i}. {project['name']}")
        print(f"     Status: {project['status']}")
        print(f"     Priority: {project['priority']}")
        print(f"     Budget: ${float(project['budget']):,.2f}")
        print(f"     Progress: {project['progress']}%")
        print(f"     Start Date: {project['start_date']}")
        print(f"     Deadline: {project['deadline']}")
        
        # Save first project ID for next step
        if i == 1:
            with open('/tmp/first_project_id.txt', 'w') as f:
                f.write(project['id'])
    
    print(f"\n✅ First project ID saved for next step!")
    
else:
    print(f"❌ Failed: {response.status_code}")
    print(response.text)

print("\n" + "=" * 70)
