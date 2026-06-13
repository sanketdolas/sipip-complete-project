import axios from 'axios';

// Create axios instance
const API = axios.create({
  baseURL: 'http://localhost:8000/api',
});

// Add token to requests
API.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

// Authentication
export const login = (email, password) =>
  API.post('/auth/login/', { email, password });

export const getMe = () =>
  API.get('/auth/me/');

// Projects
export const getProjects = () =>
  API.get('/projects/projects/');

export const getProjectDetails = (projectId) =>
  API.get(`/projects/projects/${projectId}/`);

export const createProject = (projectData) =>
  API.post('/projects/projects/', projectData);

export const updateProject = (projectId, projectData) =>
  API.patch(`/projects/projects/${projectId}/`, projectData);

export const deleteProject = (projectId) =>
  API.delete(`/projects/projects/${projectId}/`);

// Tasks
export const getTasks = () =>
  API.get('/projects/tasks/');

export const getTaskDetails = (taskId) =>
  API.get(`/projects/tasks/${taskId}/`);

export const createTask = (taskData) =>
  API.post('/projects/tasks/', taskData);

export const updateTask = (taskId, taskData) =>
  API.patch(`/projects/tasks/${taskId}/`, taskData);

export const deleteTask = (taskId) =>
  API.delete(`/projects/tasks/${taskId}/`);

// Employees
export const getEmployees = () =>
  API.get('/accounts/employees/');

export const createEmployee = (employeeData) =>
  API.post('/accounts/employees/', employeeData);

export const updateEmployee = (employeeId, employeeData) =>
  API.patch(`/accounts/employees/${employeeId}/`, employeeData);

export const deleteEmployee = (employeeId) =>
  API.delete(`/accounts/employees/${employeeId}/`);

// Stakeholders
export const getStakeholders = () =>
  API.get('/accounts/stakeholders/');

export const createStakeholder = (stakeholderData) =>
  API.post('/accounts/stakeholders/', stakeholderData);

export const updateStakeholder = (stakeholderId, stakeholderData) =>
  API.patch(`/accounts/stakeholders/${stakeholderId}/`, stakeholderData);

export const deleteStakeholder = (stakeholderId) =>
  API.delete(`/accounts/stakeholders/${stakeholderId}/`);

export default API;
