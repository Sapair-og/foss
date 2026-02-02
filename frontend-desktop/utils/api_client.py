import requests
import json

class APIClient:
    """Client for interacting with the Django backend API"""
    
    def __init__(self, base_url='http://localhost:8000/api'):
        self.base_url = base_url
        self.token = None
        self.session = requests.Session()
    
    def set_token(self, token):
        """Set authentication token"""
        self.token = token
        self.session.headers.update({'Authorization': f'Token {token}'})
    
    def clear_token(self):
        """Clear authentication token"""
        self.token = None
        if 'Authorization' in self.session.headers:
            del self.session.headers['Authorization']
    
    def login(self, username, password):
        """Login user"""
        url = f'{self.base_url}/auth/login/'
        response = self.session.post(url, json={'username': username, 'password': password})
        response.raise_for_status()
        data = response.json()
        self.set_token(data['token'])
        return data
    
    def register(self, username, password, email=''):
        """Register new user"""
        url = f'{self.base_url}/auth/register/'
        response = self.session.post(url, json={
            'username': username,
            'password': password,
            'email': email
        })
        response.raise_for_status()
        data = response.json()
        self.set_token(data['token'])
        return data
    
    def logout(self):
        """Logout user"""
        url = f'{self.base_url}/auth/logout/'
        try:
            self.session.post(url)
        except:
            pass
        self.clear_token()
    
    def upload_csv(self, file_path, dataset_name):
        """Upload CSV file"""
        url = f'{self.base_url}/upload/'
        with open(file_path, 'rb') as f:
            files = {'file': f}
            data = {'name': dataset_name}
            response = self.session.post(url, files=files, data=data)
        response.raise_for_status()
        return response.json()
    
    def get_datasets(self):
        """Get all datasets"""
        url = f'{self.base_url}/datasets/'
        response = self.session.get(url)
        response.raise_for_status()
        return response.json()
    
    def get_dataset(self, dataset_id):
        """Get dataset by ID"""
        url = f'{self.base_url}/datasets/{dataset_id}/'
        response = self.session.get(url)
        response.raise_for_status()
        return response.json()
    
    def get_dataset_summary(self, dataset_id):
        """Get dataset summary"""
        url = f'{self.base_url}/datasets/{dataset_id}/summary/'
        response = self.session.get(url)
        response.raise_for_status()
        return response.json()
    
    def get_statistics(self):
        """Get overall statistics"""
        url = f'{self.base_url}/statistics/'
        response = self.session.get(url)
        response.raise_for_status()
        return response.json()
    
    def download_pdf(self, dataset_id, save_path):
        """Download PDF report"""
        url = f'{self.base_url}/datasets/{dataset_id}/download_pdf/'
        response = self.session.get(url)
        response.raise_for_status()
        with open(save_path, 'wb') as f:
            f.write(response.content)
        return save_path
    
    def delete_dataset(self, dataset_id):
        """Delete dataset"""
        url = f'{self.base_url}/datasets/{dataset_id}/'
        response = self.session.delete(url)
        response.raise_for_status()
        return True
