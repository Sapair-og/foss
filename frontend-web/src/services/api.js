import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/api';

// Create axios instance
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests if available
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Token ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Auth API
export const authAPI = {
  register: (userData) => api.post('/auth/register/', userData),
  login: (credentials) => api.post('/auth/login/', credentials),
  logout: () => api.post('/auth/logout/'),
};

// Dataset API
export const datasetAPI = {
  getAll: () => api.get('/datasets/'),
  getById: (id) => api.get(`/datasets/${id}/`),
  getSummary: (id) => api.get(`/datasets/${id}/summary/`),
  downloadPDF: (id) => api.get(`/datasets/${id}/download_pdf/`, { responseType: 'blob' }),
  delete: (id) => api.delete(`/datasets/${id}/`),
};

// Upload API
export const uploadAPI = {
  uploadCSV: (formData) => {
    return axios.post(`${API_BASE_URL}/upload/`, formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
        Authorization: `Token ${localStorage.getItem('token')}`,
      },
    });
  },
};

// Statistics API
export const statisticsAPI = {
  getOverall: () => api.get('/statistics/'),
};

export default api;
