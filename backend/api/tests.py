from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
from .models import Dataset, Equipment
import io


class AuthenticationTestCase(TestCase):
    """Test authentication endpoints"""
    
    def setUp(self):
        self.client = APIClient()
    
    def test_register_user(self):
        """Test user registration"""
        data = {
            'username': 'testuser',
            'password': 'testpass123',
            'email': 'test@example.com'
        }
        response = self.client.post('/api/auth/register/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('token', response.data)
    
    def test_login_user(self):
        """Test user login"""
        # Create user first
        User.objects.create_user(username='testuser', password='testpass123')
        
        data = {
            'username': 'testuser',
            'password': 'testpass123'
        }
        response = self.client.post('/api/auth/login/', data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('token', response.data)


class DatasetTestCase(TestCase):
    """Test dataset operations"""
    
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='testpass123')
        self.client.force_authenticate(user=self.user)
    
    def test_get_datasets(self):
        """Test getting dataset list"""
        response = self.client.get('/api/datasets/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_dataset_creation(self):
        """Test dataset is created properly"""
        dataset = Dataset.objects.create(
            name='Test Dataset',
            uploaded_by=self.user,
            total_records=5
        )
        self.assertEqual(dataset.name, 'Test Dataset')
        self.assertEqual(dataset.total_records, 5)
