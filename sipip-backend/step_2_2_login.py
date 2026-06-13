import requests
import json

print("=" * 70)
print("PHASE 2.2: TEST LOGIN ENDPOINT")
print("=" * 70)

# Step 1: Prepare the login request
url = "http://localhost:8000/api/auth/login/"
credentials = {
    "email": "admin@sipip.io",
    "password": "admin123456"
}

print("\n📤 SENDING LOGIN REQUEST")
print(f"URL: POST {url}")
print(f"Credentials: {json.dumps(credentials, indent=2)}")

# Step 2: Send the request
response = requests.post(url, json=credentials)

print(f"\n📥 RECEIVED RESPONSE")
print(f"Status Code: {response.status_code}")

if response.status_code == 200:
    data = response.json()
    
    print("\n✅ LOGIN SUCCESSFUL!")
    print(f"\nUser Information:")
    print(f"  • Email: {data['user']['email']}")
    print(f"  • Name: {data['user']['first_name']} {data['user']['last_name']}")
    print(f"  • Role: {data['user']['role']}")
    print(f"  • Verified: {data['user']['is_verified']}")
    
    print(f"\nTokens Received:")
    access_token = data['access']
    refresh_token = data['refresh']
    print(f"  • Access Token (first 50 chars): {access_token[:50]}...")
    print(f"  • Refresh Token (first 50 chars): {refresh_token[:50]}...")
    
    print(f"\n💡 HOW TO USE THIS TOKEN:")
    print(f"  For future API requests, add this header:")
    print(f"  Authorization: Bearer {access_token[:30]}...")
    
    # Save token for next step
    with open('/tmp/api_token.txt', 'w') as f:
        f.write(access_token)
    
    print(f"\n✅ Token saved for next steps!")
    
else:
    print(f"❌ Login failed!")
    print(f"Response: {response.text}")

print("\n" + "=" * 70)
print("✅ PHASE 2.2 COMPLETE - You now understand JWT authentication!")
print("=" * 70)
