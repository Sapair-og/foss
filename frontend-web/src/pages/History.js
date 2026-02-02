import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { toast } from 'react-toastify';
import { datasetAPI } from '../services/api';
import '../styles/History.css';

function History() {
  const [datasets, setDatasets] = useState([]);
  const [loading, setLoading] = useState(true);
  const navigate = useNavigate();

  useEffect(() => {
    fetchDatasets();
  }, []);

  const fetchDatasets = async () => {
    try {
      const response = await datasetAPI.getAll();
      setDatasets(response.data);
    } catch (error) {
      console.error('Error fetching datasets:', error);
      toast.error('Failed to load datasets');
    } finally {
      setLoading(false);
    }
  };

  const handleDelete = async (id, name) => {
    if (!window.confirm(`Are you sure you want to delete "${name}"?`)) {
      return;
    }

    try {
      await datasetAPI.delete(id);
      toast.success('Dataset deleted successfully');
      fetchDatasets();
    } catch (error) {
      console.error('Error deleting dataset:', error);
      toast.error('Failed to delete dataset');
    }
  };

  if (loading) {
    return <div className="loading">Loading history...</div>;
  }

  return (
    <div className="history-container">
      <div className="history-header">
        <h1>Dataset History</h1>
        <p className="history-subtitle">Last 5 uploaded datasets</p>
      </div>

      {datasets.length === 0 ? (
        <div className="empty-state">
          <h3>No datasets found</h3>
          <p>Upload your first dataset to get started</p>
          <button onClick={() => navigate('/upload')} className="primary-btn">
            Upload Dataset
          </button>
        </div>
      ) : (
        <div className="datasets-grid">
          {datasets.map((dataset) => (
            <div key={dataset.id} className="dataset-card">
              <div className="dataset-card-header">
                <h3>{dataset.name}</h3>
                <span className="dataset-badge">{dataset.total_records} records</span>
              </div>
              
              <div className="dataset-card-body">
                <div className="dataset-info-row">
                  <span className="info-label">📅 Uploaded:</span>
                  <span className="info-value">
                    {new Date(dataset.uploaded_at).toLocaleString()}
                  </span>
                </div>
                
                {dataset.uploaded_by_username && (
                  <div className="dataset-info-row">
                    <span className="info-label">👤 By:</span>
                    <span className="info-value">{dataset.uploaded_by_username}</span>
                  </div>
                )}
              </div>
              
              <div className="dataset-card-actions">
                <button
                  onClick={() => navigate(`/dataset/${dataset.id}`)}
                  className="action-btn view-btn"
                >
                  View Details
                </button>
                <button
                  onClick={() => handleDelete(dataset.id, dataset.name)}
                  className="action-btn delete-btn"
                >
                  Delete
                </button>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

export default History;
