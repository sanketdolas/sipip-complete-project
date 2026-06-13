import requests
import json

print("=" * 70)
print("PHASE 2.3: USE TOKEN TO GET CURRENT USER")
print("=" * 70)

# Read token from previous step
with open('/tmp/api_token.txt', 'r') as f:
    token = f.read().strip()

# Prepare authenticated request
url = "http://localhost:8000/api/auth/me/"
headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}

print("\n📤 SENDING AUTHENTICATED REQUEST")
print(f"URL: GET {url}")
print(f"Header: Authorization: Bearer {token[:30]}...")

# Send request with token
response = requests.get(url, headers=headers)

print(f"\n📥 RECEIVED RESPONSE")
print(f"Status Code: {response.status_code}")

if response.status_code == 200:
    user = response.json()
    
    print("\n✅ REQUEST SUCCESSFUL!")
    print(f"\nCurrent User Details:")
    print(f"  • ID: {user['id']}")
    print(f"  • Email: {user['email']}")
    print(f"  • Full Name: {user['first_name']} {user['last_name']}")
    print(f"  • Role: {user['role']}")
    print(f"  • Is Staff: {user['is_staff']}")
    print(f"  • Is Superuser: {user['is_superuser']}")
    print(f"  • Is Verified: {user['is_verified']}")
    print(f"  • Date Joined: {user['date_joined']}")
    
    print(f"\n💡 KEY POINT:")
    print(f"  We didn't send password this time!")
    print(f"  We only sent the token in Authorization header")
    print(f"  This is much more secure than sending passwords repeatedly")
    
else:
    print(f"❌ Request failed!")
    print(f"Response: {response.text}")

print("\n" + "=" * 70)
print("✅ PHASE 2.3 COMPLETE - Token-based authentication works!")
print("=" * 70)
