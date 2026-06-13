"""
Authentication Tests
Test login, register, and user management endpoints
"""
from django.test import TestCase, Client
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient, APITestCase
from rest_framework import status
import json

User = get_user_model()


class UserRegistrationTests(APITestCase):
    """User registration endpoint tests"""
    
    def setUp(self):
        self.client = APIClient()
        self.register_url = '/api/auth/register/'
    
    def test_register_success(self):
        """Test successful user registration"""
        data = {
            'email': 'newuser@test.com',
            'first_name': 'John',
            'last_name': 'Doe',
            'role': 'employee',
            'password': 'TestPass123!',
            'password2': 'TestPass123!',
        }
        response = self.client.post(self.register_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)
    
    def test_register_password_mismatch(self):
        """Test registration with mismatched passwords"""
        data = {
            'email': 'newuser@test.com',
            'first_name': 'John',
            'last_name': 'Doe',
            'role': 'employee',
            'password': 'TestPass123!',
            'password2': 'DifferentPass123!',
        }
        response = self.client.post(self.register_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
    
    def test_register_duplicate_email(self):
        """Test registration with existing email"""
        User.objects.create_user(
            email='existing@test.com',
            first_name='Existing',
            last_name='User',
            password='TestPass123!',
        )
        
        data = {
            'email': 'existing@test.com',
            'first_name': 'New',
            'last_name': 'User',
            'role': 'employee',
            'password': 'TestPass123!',
            'password2': 'TestPass123!',
        }
        response = self.client.post(self.register_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)


class UserLoginTests(APITestCase):
    """User login endpoint tests"""
    
    def setUp(self):
        self.client = APIClient()
        self.login_url = '/api/auth/login/'
        self.user = User.objects.create_user(
            email='testuser@test.com',
            first_name='Test',
            last_name='User',
            password='TestPass123!',
            is_active=True,
        )
    
    def test_login_success(self):
        """Test successful login"""
        data = {
            'email': 'testuser@test.com',
            'password': 'TestPass123!',
        }
        response = self.client.post(self.login_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)
    
    def test_login_invalid_password(self):
        """Test login with invalid password"""
        data = {
            'email': 'testuser@test.com',
            'password': 'WrongPassword!',
        }
        response = self.client.post(self.login_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
    
    def test_login_nonexistent_user(self):
        """Test login with non-existent email"""
        data = {
            'email': 'nonexistent@test.com',
            'password': 'TestPass123!',
        }
        response = self.client.post(self.login_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
    
    def test_login_inactive_user(self):
        """Test login with inactive user"""
        inactive_user = User.objects.create_user(
            email='inactive@test.com',
            first_name='Inactive',
            last_name='User',
            password='TestPass123!',
            is_active=False,
        )
        
        data = {
            'email': 'inactive@test.com',
            'password': 'TestPass123!',
        }
        response = self.client.post(self.login_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)


class UserProfileTests(APITestCase):
    """User profile endpoint tests"""
    
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            email='testuser@test.com',
            first_name='Test',
            last_name='User',
            password='TestPass123!',
        )
        self.client.force_authenticate(user=self.user)
        self.me_url = '/api/auth/me/'
    
    def test_get_profile(self):
        """Test getting current user profile"""
        response = self.client.get(self.me_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['email'], 'testuser@test.com')
    
    def test_update_profile(self):
        """Test updating user profile"""
        data = {
            'first_name': 'Updated',
            'bio': 'New bio',
        }
        response = self.client.put(self.me_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.user.refresh_from_db()
        self.assertEqual(self.user.first_name, 'Updated')
