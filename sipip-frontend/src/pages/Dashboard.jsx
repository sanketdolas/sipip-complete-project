import React, { useState } from 'react';
import ProjectsList from '../components/ProjectsList';
import TasksList from '../components/TasksList';

export default function Dashboard() {
  const [refreshTrigger, setRefreshTrigger] = useState(0);

  const handleRefresh = () => {
    setRefreshTrigger(prev => prev + 1);
  };

  return (
    <div className="dashboard-page">
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '20px' }}>
        <h2>📊 Dashboard Overview</h2>
        <button 
          onClick={handleRefresh}
          style={{
            padding: '10px 20px',
            background: '#667eea',
            color: 'white',
            border: 'none',
            borderRadius: '6px',
            cursor: 'pointer',
            fontWeight: '600'
          }}
        >
          🔄 Refresh Now
        </button>
      </div>
      <div className="dashboard-grid">
        <div className="dashboard-section">
          <ProjectsList onSelectProject={() => {}} refreshTrigger={refreshTrigger} />
        </div>
        <div className="dashboard-section">
          <TasksList refreshTrigger={refreshTrigger} />
        </div>
      </div>
      <div style={{ textAlign: 'center', color: '#999', fontSize: '12px', marginTop: '20px' }}>
        💡 Auto-refreshing every 5 seconds. Click "🔄 Refresh Now" to update immediately.
      </div>
    </div>
  );
}
