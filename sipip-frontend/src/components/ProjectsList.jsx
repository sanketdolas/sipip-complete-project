import React, { useEffect, useState } from 'react';
import { getProjects, deleteProject } from '../api/client';
import CreateProjectModal from './CreateProjectModal';
import './Projects.css';

export default function ProjectsList({ onSelectProject, refreshTrigger }) {
  const [projects, setProjects] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [filter, setFilter] = useState('all');
  const [isModalOpen, setIsModalOpen] = useState(false);

  useEffect(() => {
    fetchProjects();
  }, [refreshTrigger]);

  // Auto-refresh every 5 seconds
  useEffect(() => {
    const interval = setInterval(() => {
      fetchProjects();
    }, 5000);

    return () => clearInterval(interval);
  }, []);

  const fetchProjects = async () => {
    try {
      const response = await getProjects();
      setProjects(response.data.results || []);
      setError('');
    } catch (err) {
      setError('Failed to load projects');
      console.error(err);
    }
  };

  const handleDelete = async (projectId) => {
    if (window.confirm('Are you sure you want to delete this project?')) {
      try {
        await deleteProject(projectId);
        setProjects(projects.filter(p => p.id !== projectId));
      } catch (err) {
        setError('Failed to delete project');
      }
    }
  };

  const handleProjectCreated = () => {
    fetchProjects();
  };

  const filteredProjects = filter === 'all' 
    ? projects 
    : projects.filter(p => p.status === filter);

  const getStatusColor = (status) => {
    const colors = {
      'planning': '#FFA500',
      'active': '#4CAF50',
      'on_hold': '#FF9800',
      'completed': '#2196F3',
      'cancelled': '#F44336',
    };
    return colors[status] || '#999';
  };

  if (loading && projects.length === 0) return <div className="loading">⏳ Loading projects...</div>;

  return (
    <div className="projects-container">
      <div className="projects-header">
        <h2>📋 Projects</h2>
        <button className="btn-primary" onClick={() => setIsModalOpen(true)}>
          ➕ New Project
        </button>
      </div>

      <CreateProjectModal 
        isOpen={isModalOpen}
        onClose={() => setIsModalOpen(false)}
        onSuccess={handleProjectCreated}
      />

      <div className="filter-buttons">
        <button 
          className={filter === 'all' ? 'active' : ''}
          onClick={() => setFilter('all')}
        >
          All ({projects.length})
        </button>
        <button 
          className={filter === 'planning' ? 'active' : ''}
          onClick={() => setFilter('planning')}
        >
          Planning
        </button>
        <button 
          className={filter === 'active' ? 'active' : ''}
          onClick={() => setFilter('active')}
        >
          Active
        </button>
        <button 
          className={filter === 'completed' ? 'active' : ''}
          onClick={() => setFilter('completed')}
        >
          Completed
        </button>
      </div>

      {error && <div className="error-message">❌ {error}</div>}

      <div className="projects-grid">
        {filteredProjects.map(project => (
          <div key={project.id} className="project-card">
            <div 
              className="project-status"
              style={{ backgroundColor: getStatusColor(project.status) }}
            >
              {project.status.toUpperCase()}
            </div>

            <h3>{project.name}</h3>
            <p className="description">{project.description}</p>

            <div className="project-details">
              <div className="detail-row">
                <span>💰 Budget:</span>
                <strong>${parseFloat(project.budget).toLocaleString()}</strong>
              </div>
              <div className="detail-row">
                <span>⏱️ Progress:</span>
                <strong>{project.progress}%</strong>
              </div>
              <div className="detail-row">
                <span>📅 Start:</span>
                <strong>{project.start_date}</strong>
              </div>
              <div className="detail-row">
                <span>🎯 Deadline:</span>
                <strong>{project.deadline}</strong>
              </div>
            </div>

            <div className="progress-bar">
              <div 
                className="progress-fill" 
                style={{ width: `${project.progress}%` }}
              ></div>
            </div>

            <div className="project-actions">
              <button 
                className="btn-secondary"
                onClick={() => onSelectProject(project.id)}
              >
                View Details
              </button>
              <button 
                className="btn-danger"
                onClick={() => handleDelete(project.id)}
              >
                Delete
              </button>
            </div>
          </div>
        ))}
      </div>

      {filteredProjects.length === 0 && (
        <div className="empty-state">
          <p>📭 No projects found</p>
        </div>
      )}
    </div>
  );
}
