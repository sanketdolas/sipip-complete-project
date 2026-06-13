import React, { useState } from 'react';
import Login from './components/Auth';
import Dashboard from './pages/Dashboard';
import ProjectsPage from './pages/ProjectsPage';
import TasksPage from './pages/TasksPage';
import EmployeesPage from './pages/EmployeesPage';
import StakeholdersPage from './pages/StakeholdersPage';
import './index.css';

export default function App() {
  const [user, setUser] = useState(null);
  const [currentPage, setCurrentPage] = useState('dashboard');

  const handleLoginSuccess = (userData) => {
    setUser(userData);
    setCurrentPage('dashboard');
  };

  const handleLogout = () => {
    localStorage.removeItem('token');
    localStorage.removeItem('user');
    setUser(null);
    setCurrentPage('dashboard');
  };

  if (!user) {
    return <Login onLoginSuccess={handleLoginSuccess} />;
  }

  return (
    <div className="app">
      {/* Header */}
      <header className="app-header">
        <div className="header-content">
          <h1>🎯 SIPIP Portal</h1>
          <div className="user-info">
            <span>Welcome, {user.first_name}!</span>
          </div>
        </div>
      </header>

      {/* Navigation */}
      <nav className="app-nav">
        <div className="nav-content">
          <button 
            className={`nav-item ${currentPage === 'dashboard' ? 'active' : ''}`}
            onClick={() => setCurrentPage('dashboard')}
          >
            📊 Dashboard
          </button>
          <button 
            className={`nav-item ${currentPage === 'projects' ? 'active' : ''}`}
            onClick={() => setCurrentPage('projects')}
          >
            📋 Projects
          </button>
          <button 
            className={`nav-item ${currentPage === 'tasks' ? 'active' : ''}`}
            onClick={() => setCurrentPage('tasks')}
          >
            ✓ Tasks
          </button>
          <button 
            className={`nav-item ${currentPage === 'employees' ? 'active' : ''}`}
            onClick={() => setCurrentPage('employees')}
          >
            👥 Employees
          </button>
          <button 
            className={`nav-item ${currentPage === 'stakeholders' ? 'active' : ''}`}
            onClick={() => setCurrentPage('stakeholders')}
          >
            🤝 Stakeholders
          </button>
          
          <button 
            className="nav-logout"
            onClick={handleLogout}
          >
            🚪 Logout
          </button>
        </div>
      </nav>

      {/* Page Content */}
      <main className="app-main">
        {currentPage === 'dashboard' && <Dashboard />}
        {currentPage === 'projects' && <ProjectsPage />}
        {currentPage === 'tasks' && <TasksPage />}
        {currentPage === 'employees' && <EmployeesPage />}
        {currentPage === 'stakeholders' && <StakeholdersPage />}
      </main>
    </div>
  );
}
