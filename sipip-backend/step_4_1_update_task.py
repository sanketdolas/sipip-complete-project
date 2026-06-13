import requests
import json

print("=" * 70)
print("PHASE 4.1: UPDATE A TASK (CRUD - UPDATE)")
print("=" * 70)

with open('/tmp/api_token.txt', 'r') as f:
    token = f.read().strip()

with open('/tmp/first_task_id.txt', 'r') as f:
    task_id = f.read().strip()

url = f"http://localhost:8000/api/projects/tasks/{task_id}/"
headers = {"Authorization": f"Bearer {token}"}

# Current state
print(f"\n📤 STEP 1: GET CURRENT TASK STATE")
response = requests.get(url, headers=headers)
if response.status_code == 200:
    task = response.json()
    print(f"Task Title: {task['title']}")
    print(f"Current Status: {task['status']}")
    print(f"Current Progress: {task['progress']}%")

# Update the task
print(f"\n📤 STEP 2: SEND UPDATE REQUEST")
update_data = {
    "status": "active",
    "progress": 50
}
print(f"New Status: {update_data['status']}")
print(f"New Progress: {update_data['progress']}%")

response = requests.patch(url, json=update_data, headers=headers)

if response.status_code == 200:
    print(f"\n✅ UPDATE SUCCESSFUL!")
    task = response.json()
    print(f"Updated Status: {task['status']}")
    print(f"Updated Progress: {task['progress']}%")
    print(f"\n💡 WHAT YOU LEARNED:")
    print(f"  • How to use PATCH to partially update a resource")
    print(f"  • Status codes: 200 means successful update")
    print(f"  • Response includes updated data")
else:
    print(f"❌ Failed: {response.status_code}")
    print(response.text)

print("\n" + "=" * 70)
