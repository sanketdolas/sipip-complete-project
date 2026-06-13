import requests
import json

with open('/tmp/api_token.txt', 'r') as f:
    token = f.read().strip()

url = "http://localhost:8000/api/auth/me/"
headers = {"Authorization": f"Bearer {token}"}
response = requests.get(url, headers=headers)

if response.status_code == 200:
    user = response.json()
    print("\n✅ CURRENT USER (Raw Response):")
    print(json.dumps(user, indent=2))
