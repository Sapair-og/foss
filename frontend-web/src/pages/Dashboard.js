import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { Chart as ChartJS, ArcElement, CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend } from 'chart.js';
import { Pie, Bar } from 'react-chartjs-2';
import { toast } from 'react-toastify';
import { statisticsAPI, datasetAPI } from '../services/api';
import '../styles/Dashboard.css';

ChartJS.register(ArcElement, CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend);

function Dashboard() {
  const [statistics, setStatistics] = useState(null);
  const [datasets, setDatasets] = useState([]);
  const [loading, setLoading] = useState(true);
  const navigate = useNavigate();

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      const [statsResponse, datasetsResponse] = await Promise.all([
        statisticsAPI.getOverall(),
        datasetAPI.getAll(),
      ]);
      setStatistics(statsResponse.data);
      setDatasets(datasetsResponse.data);
    } catch (error) {
      console.error('Error fetching data:', error);
      toast.error('Failed to load dashboard data');
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return <div className="loading">Loading dashboard...</div>;
  }

  if (!statistics || statistics.total_equipments === 0) {
    return (
      <div className="dashboard-container">
        <div className="empty-state">
          <h2>Welcome to Chemical Equipment Visualizer</h2>
          <p>No data available yet. Upload your first dataset to get started!</p>
          <button onClick={() => navigate('/upload')} className="primary-btn">
            Upload Dataset
          </button>
        </div>
      </div>
    );
  }

  // Prepare chart data
  const typeDistributionData = {
    labels: statistics.type_distribution.map(item => item.equipment_type),
    datasets: [
      {
        label: 'Equipment Count',
        data: statistics.type_distribution.map(item => item.count),
        backgroundColor: [
          'rgba(255, 99, 132, 0.6)',
          'rgba(54, 162, 235, 0.6)',
          'rgba(255, 206, 86, 0.6)',
          'rgba(75, 192, 192, 0.6)',
          'rgba(153, 102, 255, 0.6)',
          'rgba(255, 159, 64, 0.6)',
        ],
        borderColor: [
          'rgba(255, 99, 132, 1)',
          'rgba(54, 162, 235, 1)',
          'rgba(255, 206, 86, 1)',
          'rgba(75, 192, 192, 1)',
          'rgba(153, 102, 255, 1)',
          'rgba(255, 159, 64, 1)',
        ],
        borderWidth: 1,
      },
    ],
  };

  const averagesData = {
    labels: ['Flowrate', 'Pressure', 'Temperature'],
    datasets: [
      {
        label: 'Average Values',
        data: [
          statistics.average_flowrate,
          statistics.average_pressure,
          statistics.average_temperature,
        ],
        backgroundColor: 'rgba(54, 162, 235, 0.6)',
        borderColor: 'rgba(54, 162, 235, 1)',
        borderWidth: 1,
      },
    ],
  };

  return (
    <div className="dashboard-container">
      <div className="dashboard-header">
        <h1>Dashboard Overview</h1>
        <button onClick={() => navigate('/upload')} className="primary-btn">
          Upload New Dataset
        </button>
      </div>

      <div className="stats-grid">
        <div className="stat-card">
          <div className="stat-icon">📊</div>
          <div className="stat-info">
            <h3>Total Datasets</h3>
            <p className="stat-value">{statistics.total_datasets}</p>
          </div>
        </div>
        
        <div className="stat-card">
          <div className="stat-icon">⚙️</div>
          <div className="stat-info">
            <h3>Total Equipment</h3>
            <p className="stat-value">{statistics.total_equipments}</p>
          </div>
        </div>
        
        <div className="stat-card">
          <div className="stat-icon">💧</div>
          <div className="stat-info">
            <h3>Avg Flowrate</h3>
            <p className="stat-value">{statistics.average_flowrate}</p>
          </div>
        </div>
        
        <div className="stat-card">
          <div className="stat-icon">🔧</div>
          <div className="stat-info">
            <h3>Avg Pressure</h3>
            <p className="stat-value">{statistics.average_pressure}</p>
          </div>
        </div>
      </div>

      <div className="charts-container">
        <div className="chart-card">
          <h2>Equipment Type Distribution</h2>
          <div className="chart-wrapper">
            <Pie data={typeDistributionData} options={{ responsive: true, maintainAspectRatio: true }} />
          </div>
        </div>
        
        <div className="chart-card">
          <h2>Average Parameters</h2>
          <div className="chart-wrapper">
            <Bar 
              data={averagesData} 
              options={{ 
                responsive: true, 
                maintainAspectRatio: true,
                scales: {
                  y: {
                    beginAtZero: true
                  }
                }
              }} 
            />
          </div>
        </div>
      </div>

      <div className="recent-datasets">
        <h2>Recent Datasets</h2>
        <div className="dataset-list">
          {datasets.map((dataset) => (
            <div key={dataset.id} className="dataset-item" onClick={() => navigate(`/dataset/${dataset.id}`)}>
              <div className="dataset-info">
                <h3>{dataset.name}</h3>
                <p className="dataset-meta">
                  {dataset.total_records} records • Uploaded: {new Date(dataset.uploaded_at).toLocaleDateString()}
                </p>
              </div>
              <button className="view-btn">View Details →</button>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}

export default Dashboard;
