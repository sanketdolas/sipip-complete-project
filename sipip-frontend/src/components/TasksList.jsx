import React, { useEffect, useState } from 'react';
import { getTasks, updateTask } from '../api/client';
import './Tasks.css';

export default function TasksList({ refreshTrigger }) {
  const [tasks, setTasks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchTasks();
  }, [refreshTrigger]);

  // Auto-refresh every 5 seconds
  useEffect(() => {
    const interval = setInterval(() => {
      fetchTasks();
    }, 5000);

    return () => clearInterval(interval);
  }, []);

  const fetchTasks = async () => {
    try {
      const response = await getTasks();
      setTasks(response.data.results || []);
      setError('');
    } catch (err) {
      setError('Failed to load tasks');
      console.error(err);
    }
  };

  const handleStatusChange = async (taskId, newStatus) => {
    try {
      await updateTask(taskId, { status: newStatus });
      setTasks(tasks.map(t => 
        t.id === taskId ? { ...t, status: newStatus } : t
      ));
    } catch (err) {
      setError('Failed to update task');
    }
  };

  const getPriorityColor = (priority) => {
    const colors = {
      'low': '#4CAF50',
      'medium': '#FF9800',
      'high': '#F44336',
      'critical': '#9C27B0',
    };
    return colors[priority] || '#999';
  };

  if (loading && tasks.length === 0) return <div className="loading">⏳ Loading tasks...</div>;

  return (
    <div className="tasks-container">
      <h2>✓ Tasks ({tasks.length})</h2>

      {error && <div className="error-message">❌ {error}</div>}

      <div className="tasks-list">
        {tasks.map(task => (
          <div key={task.id} className="task-item">
            <div className="task-header">
              <div className="task-code-name">
                <span className="task-code">[{task.task_code}]</span>
                <h4>{task.title}</h4>
              </div>
              <span 
                className="priority-badge"
                style={{ backgroundColor: getPriorityColor(task.priority) }}
              >
                {task.priority.toUpperCase()}
              </span>
            </div>

            <div className="task-details">
              <div className="detail-item">
                <span className="label">Status:</span>
                <select 
                  value={task.status}
                  onChange={(e) => handleStatusChange(task.id, e.target.value)}
                  className="status-select"
                >
                  <option value="pending">⏳ Pending</option>
                  <option value="active">⚙️ Active</option>
                  <option value="review">👀 Review</option>
                  <option value="completed">✅ Completed</option>
                  <option value="cancelled">❌ Cancelled</option>
                </select>
              </div>

              <div className="detail-item">
                <span className="label">Progress:</span>
                <strong>{task.progress}%</strong>
              </div>

              <div className="detail-item">
                <span className="label">Due Date:</span>
                <strong>{task.due_date}</strong>
              </div>
            </div>

            <div className="progress-bar">
              <div 
                className="progress-fill" 
                style={{ width: `${task.progress}%` }}
              ></div>
            </div>
          </div>
        ))}
      </div>

      {tasks.length === 0 && (
        <div className="empty-state">
          <p>📭 No tasks found</p>
        </div>
      )}
    </div>
  );
}
