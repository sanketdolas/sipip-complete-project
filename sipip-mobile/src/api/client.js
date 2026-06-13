import axios from 'axios';
import AsyncStorage from '@react-native-async-storage/async-storage';

const API_URL = 'http://192.168.x.x:8000/api';  // Replace with your computer IP

const api = axios.create({
  baseURL: API_URL,
  timeout: 10000,
});

// Add token to requests
api.interceptors.request.use(
  async (config) => {
    const token = await AsyncStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

// Authentication
export const login = (email, password) =>
  api.post('/auth/login/', { email, password });

export const getMe = () => api.get('/auth/me/');

// Projects
export const getProjects = () =>
  api.get('/projects/projects/');

export const getProjectDetails = (projectId) =>
  api.get(`/projects/projects/${projectId}/`);

export const createProject = (projectData) =>
  api.post('/projects/projects/', projectData);

export const updateProject = (projectId, projectData) =>
  api.patch(`/projects/projects/${projectId}/`, projectData);

export const deleteProject = (projectId) =>
  api.delete(`/projects/projects/${projectId}/`);

// Tasks
export const getTasks = () =>
  api.get('/projects/tasks/');

export const updateTask = (taskId, taskData) =>
  api.patch(`/projects/tasks/${taskId}/`, taskData);

// Employees
export const getEmployees = () =>
  api.get('/auth/employees/');

// Stakeholders
export const getStakeholders = () =>
  api.get('/auth/stakeholders/');

export default api;
