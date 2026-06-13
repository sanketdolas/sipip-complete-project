import React, { useEffect, useState } from 'react';
import { getStakeholders } from '../api/client';
import './Pages.css';

export default function StakeholdersPage() {
  const [stakeholders, setStakeholders] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchStakeholders();
  }, []);

  // Auto-refresh every 5 seconds
  useEffect(() => {
    const interval = setInterval(() => {
      fetchStakeholders();
    }, 5000);

    return () => clearInterval(interval);
  }, []);

  const fetchStakeholders = async () => {
    try {
      const response = await getStakeholders();
      const data = response.data.results || response.data || [];
      setStakeholders(Array.isArray(data) ? data : []);
      setError('');
    } catch (err) {
      setError('Failed to load stakeholders');
      console.error(err);
    }
  };

  if (loading && stakeholders.length === 0) return <div className="loading">⏳ Loading stakeholders...</div>;

  return (
    <div className="page-container">
      <h2>🤝 Stakeholders ({stakeholders.length})</h2>

      {error && <div className="error-message">❌ {error}</div>}

      {stakeholders.length === 0 ? (
        <div className="empty-state">
          <p>📭 No stakeholders found</p>
        </div>
      ) : (
        <div className="grid-container">
          {stakeholders.map(stakeholder => {
            const user = stakeholder.user || {};
            return (
              <div key={stakeholder.id} className="card">
                <div className="card-header">
                  <h3>{user.first_name} {user.last_name}</h3>
                  <span className="badge">{stakeholder.organization}</span>
                </div>

                <div className="card-body">
                  <div className="info-row">
                    <span>📧 Email:</span>
                    <strong>{user.email}</strong>
                  </div>
                  <div className="info-row">
                    <span>🏢 Organization:</span>
                    <strong>{stakeholder.organization}</strong>
                  </div>
                  <div className="info-row">
                    <span>💼 Title:</span>
                    <strong>{stakeholder.title || 'N/A'}</strong>
                  </div>
                  <div className="info-row">
                    <span>📞 Phone:</span>
                    <strong>{stakeholder.phone || 'N/A'}</strong>
                  </div>
                  <div className="info-row">
                    <span>🔗 Engagement:</span>
                    <strong>{stakeholder.engagement_level || 'N/A'}</strong>
                  </div>
                </div>
              </div>
            );
          })}
        </div>
      )}

      <div style={{ textAlign: 'center', color: '#999', fontSize: '12px', marginTop: '20px' }}>
        💡 Auto-refreshing every 5 seconds
      </div>
    </div>
  );
}
