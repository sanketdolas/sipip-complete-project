import React, { useState } from 'react';
import { login } from '../api/client';
import './Auth.css';

export default function Login({ onLoginSuccess }) {
  const [email, setEmail] = useState('admin@sipip.io');
  const [password, setPassword] = useState('admin123456');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    try {
      const response = await login(email, password);
      const { access, user } = response.data;

      // Save token and user info
      localStorage.setItem('token', access);
      localStorage.setItem('user', JSON.stringify(user));

      setLoading(false);
      onLoginSuccess(user);
    } catch (err) {
      setError(err.response?.data?.detail || 'Login failed');
      setLoading(false);
    }
  };

  return (
    <div className="auth-container">
      <div className="auth-card">
        <div className="auth-header">
          <h1>🎯 SIPIP Portal</h1>
          <p>Stakeholder Insights & Performance Intelligence</p>
        </div>

        <form onSubmit={handleSubmit} className="auth-form">
          <div className="form-group">
            <label htmlFor="email">Email</label>
            <input
              id="email"
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="Enter your email"
              required
            />
          </div>

          <div className="form-group">
            <label htmlFor="password">Password</label>
            <input
              id="password"
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              placeholder="Enter your password"
              required
            />
          </div>

          {error && <div className="error-message">❌ {error}</div>}

          <button type="submit" disabled={loading} className="btn-primary">
            {loading ? 'Logging in...' : 'Login'}
          </button>

          <div className="login-info">
            <p><strong>Demo Credentials:</strong></p>
            <p>📧 Email: admin@sipip.io</p>
            <p>🔐 Password: admin123456</p>
          </div>
        </form>
      </div>
    </div>
  );
}
