import React from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { toast } from 'react-toastify';
import { authAPI } from '../services/api';
import { useTheme } from '../context/ThemeContext';
import '../styles/Navbar.css';

function Navbar({ isAuthenticated, user, onLogout }) {
  const navigate = useNavigate();
  const { theme, toggleTheme } = useTheme();

  const handleLogout = async () => {
    try {
      await authAPI.logout();
      onLogout();
      toast.success('Logged out successfully!');
      navigate('/login');
    } catch (error) {
      console.error('Logout error:', error);
      onLogout(); // Logout anyway
      navigate('/login');
    }
  };

  return (
    <nav className="navbar">
      <div className="navbar-container">
        <Link to="/" className="navbar-logo">
          <span className="logo-icon">⚗️</span>
          Chemical Equipment Visualizer
        </Link>
        
        <ul className="navbar-menu">
          <li className="navbar-item">
            <Link to="/dashboard" className="navbar-link">Dashboard</Link>
          </li>
          <li className="navbar-item">
            <Link to="/upload" className="navbar-link">Upload Data</Link>
          </li>
          <li className="navbar-item">
            <Link to="/history" className="navbar-link">History</Link>
          </li>
          
          {isAuthenticated ? (
            <>
              <li className="navbar-item navbar-user">
                <span>👤 {user?.username}</span>
              </li>
              <li className="navbar-item">
                <button 
                  onClick={toggleTheme} 
                  className="theme-toggle-btn"
                  title={theme === 'light' ? 'Switch to Dark Mode' : 'Switch to Light Mode'}
                >
                  {theme === 'light' ? '🌙' : '☀️'}
                </button>
              </li>
              <li className="navbar-item">
                <button onClick={handleLogout} className="navbar-btn logout-btn">
                  Logout
                </button>
              </li>
            </>
          ) : (
            <>
              <li className="navbar-item">
                <Link to="/login" className="navbar-btn">Login</Link>
              </li>
              <li className="navbar-item">
                <Link to="/register" className="navbar-btn register-btn">Register</Link>
              </li>
            </>
          )}
        </ul>
      </div>
    </nav>
  );
}

export default Navbar;
