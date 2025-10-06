import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';
const WS_BASE_URL = import.meta.env.VITE_WS_URL || 'ws://localhost:8000';

// Create axios instance with default config
const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor for adding auth token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('authToken');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor for error handling
api.interceptors.response.use(
  (response) => response.data,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('authToken');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

export const apiService = {
  // Authentication
  login: async (email, password) => {
    const response = await api.post('/api/auth/login', { email, password });
    if (response.token) {
      localStorage.setItem('authToken', response.token);
    }
    return response;
  },

  register: async (userData) => {
    return await api.post('/api/auth/register', userData);
  },

  logout: () => {
    localStorage.removeItem('authToken');
  },

  // Dashboard stats
  getStats: async () => {
    try {
      return await api.get('/api/dashboard/stats');
    } catch (error) {
      console.error('Error fetching stats:', error);
      // Return mock data if backend is not available
      return {
        totalReports: '1,949',
        criticalIssues: '89',
        activeUsers: '3,247',
        avgResponseTime: '2.4h',
        conditionBreakdown: {
          smooth: 1247,
          rough: 423,
          pothole: 89,
          speedBump: 156,
          construction: 34
        }
      };
    }
  },

  // Road conditions
  getRoadConditions: async (params = {}) => {
    return await api.get('/api/conditions', { params });
  },

  getConditionById: async (id) => {
    return await api.get(`/api/conditions/${id}`);
  },

  createCondition: async (data) => {
    return await api.post('/api/conditions', data);
  },

  updateCondition: async (id, data) => {
    return await api.put(`/api/conditions/${id}`, data);
  },

  deleteCondition: async (id) => {
    return await api.delete(`/api/conditions/${id}`);
  },

  // Analytics
  getAnalytics: async (timeRange = '7d') => {
    return await api.get('/api/analytics', { params: { range: timeRange } });
  },

  getHeatmapData: async (bounds) => {
    return await api.get('/api/analytics/heatmap', { params: bounds });
  },

  // User profile
  getProfile: async () => {
    return await api.get('/api/users/profile');
  },

  updateProfile: async (data) => {
    return await api.put('/api/users/profile', data);
  },

  // Notifications
  getNotifications: async () => {
    return await api.get('/api/notifications');
  },

  markNotificationRead: async (id) => {
    return await api.put(`/api/notifications/${id}/read`);
  },

  // WebSocket connection for real-time updates
  connectWebSocket: (onMessage) => {
    const ws = new WebSocket(`${WS_BASE_URL}/ws/realtime`);
    
    ws.onmessage = (event) => {
      try {
        const data = JSON.parse(event.data);
        onMessage(data);
      } catch (error) {
        console.error('Error parsing WebSocket message:', error);
      }
    };

    ws.onerror = (error) => {
      console.error('WebSocket error:', error);
    };

    return ws;
  },

  // File upload (for sensor data, images, etc.)
  uploadFile: async (file, type = 'sensor_data') => {
    const formData = new FormData();
    formData.append('file', file);
    formData.append('type', type);
    
    return await api.post('/api/upload', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
  },

  // Reports
  generateReport: async (params) => {
    return await api.post('/api/reports/generate', params);
  },

  downloadReport: async (reportId) => {
    return await api.get(`/api/reports/${reportId}/download`, {
      responseType: 'blob',
    });
  },
};

export default api;