import React, { useEffect, useState } from 'react';
import { getEmployees } from '../api/client';
import './Pages.css';

export default function EmployeesPage() {
  const [employees, setEmployees] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchEmployees();
  }, []);

  // Auto-refresh every 5 seconds
  useEffect(() => {
    const interval = setInterval(() => {
      fetchEmployees();
    }, 5000);

    return () => clearInterval(interval);
  }, []);

  const fetchEmployees = async () => {
    try {
      const response = await getEmployees();
      const data = response.data.results || response.data || [];
      setEmployees(Array.isArray(data) ? data : []);
      setError('');
    } catch (err) {
      setError('Failed to load employees');
      console.error(err);
    }
  };

  if (loading && employees.length === 0) return <div className="loading">⏳ Loading employees...</div>;

  return (
    <div className="page-container">
      <h2>👥 Employees ({employees.length})</h2>

      {error && <div className="error-message">❌ {error}</div>}

      {employees.length === 0 ? (
        <div className="empty-state">
          <p>📭 No employees found</p>
        </div>
      ) : (
        <div className="grid-container">
          {employees.map(emp => {
            const user = emp.user || {};
            return (
              <div key={emp.id} className="card">
                <div className="card-header">
                  <h3>{user.first_name} {user.last_name}</h3>
                  <span className="badge">{emp.department}</span>
                </div>

                <div className="card-body">
                  <div className="info-row">
                    <span>📧 Email:</span>
                    <strong>{user.email}</strong>
                  </div>
                  <div className="info-row">
                    <span>🏢 Department:</span>
                    <strong>{emp.department}</strong>
                  </div>
                  <div className="info-row">
                    <span>💼 Role:</span>
                    <strong>{emp.role || 'N/A'}</strong>
                  </div>
                  <div className="info-row">
                    <span>📞 Phone:</span>
                    <strong>{emp.phone || 'N/A'}</strong>
                  </div>
                  <div className="info-row">
                    <span>📍 Location:</span>
                    <strong>{emp.location || 'N/A'}</strong>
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
