import requests

print("=" * 70)
print("PHASE 3.3: LIST ALL TASKS")
print("=" * 70)

with open('/tmp/api_token.txt', 'r') as f:
    token = f.read().strip()

url = "http://localhost:8000/api/projects/tasks/"
headers = {"Authorization": f"Bearer {token}"}

print(f"\n📤 REQUEST")
print(f"Method: GET")
print(f"URL: {url}")

response = requests.get(url, headers=headers)

if response.status_code == 200:
    data = response.json()
    tasks = data.get('results', [])
    
    print(f"\n✅ SUCCESS!")
    print(f"Total Tasks: {len(tasks)}")
    
    print(f"\n📋 TASKS LIST:")
    for i, task in enumerate(tasks, 1):
        print(f"\n  {i}. [{task['task_code']}] {task['title']}")
        print(f"     Status: {task['status']}")
        print(f"     Priority: {task['priority']}")
        print(f"     Progress: {task['progress']}%")
        print(f"     Due Date: {task['due_date']}")
        
        if i == 1:
            with open('/tmp/first_task_id.txt', 'w') as f:
                f.write(task['id'])
    
    print(f"\n✅ First task ID saved!")
    
else:
    print(f"❌ Failed: {response.status_code}")

print("\n" + "=" * 70)
