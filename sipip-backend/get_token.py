import requests
import json

# Login with test user
response = requests.post('http://localhost:8000/api/auth/login/', json={
    'email': 'testuser@sipip.io',
    'password': 'testpass123'
})

if response.status_code == 200:
    data = response.json()
    token = data.get('access')
    print('✅ Authentication Successful!')
    print(f'Access Token (first 50 chars): {token[:50]}...')
    print(f'\n🔐 FULL TOKEN (save this for API calls):')
    print(token)
    
    # Save token to file for later use
    with open('/tmp/token.txt', 'w') as f:
        f.write(token)
    print('\n✅ Token saved to /tmp/token.txt')
else:
    print(f'❌ Login failed: {response.status_code}')
    print(response.text[:500])
