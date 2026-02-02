import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { Chart as ChartJS, ArcElement, CategoryScale, LinearScale, BarElement, PointElement, LineElement, Title, Tooltip, Legend } from 'chart.js';
import { Pie, Bar } from 'react-chartjs-2';
import { toast } from 'react-toastify';
import { datasetAPI } from '../services/api';
import '../styles/DatasetDetail.css';

ChartJS.register(ArcElement, CategoryScale, LinearScale, BarElement, PointElement, LineElement, Title, Tooltip, Legend);

function DatasetDetail() {
  const { id } = useParams();
  const navigate = useNavigate();
  const [dataset, setDataset] = useState(null);
  const [summary, setSummary] = useState(null);
  const [loading, setLoading] = useState(true);
  const [activeTab, setActiveTab] = useState('overview');

  useEffect(() => {
    fetchDatasetDetails();
  }, [id]);

  const fetchDatasetDetails = async () => {
    try {
      const [datasetResponse, summaryResponse] = await Promise.all([
        datasetAPI.getById(id),
        datasetAPI.getSummary(id),
      ]);
      setDataset(datasetResponse.data);
      setSummary(summaryResponse.data);
    } catch (error) {
      console.error('Error fetching dataset:', error);
      toast.error('Failed to load dataset details');
      navigate('/history');
    } finally {
      setLoading(false);
    }
  };

  const handleDownloadPDF = async () => {
    try {
      const response = await datasetAPI.downloadPDF(id);
      const url = window.URL.createObjectURL(new Blob([response.data]));
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', `${dataset.name}_report.pdf`);
      document.body.appendChild(link);
      link.click();
      link.remove();
      toast.success('PDF downloaded successfully!');
    } catch (error) {
      console.error('Error downloading PDF:', error);
      toast.error('Failed to download PDF');
    }
  };

  if (loading) {
    return <div className="loading">Loading dataset details...</div>;
  }

  if (!dataset || !summary) {
    return <div className="error">Dataset not found</div>;
  }

  // Prepare chart data
  const typeDistributionData = {
    labels: summary.type_distribution.map(item => item.equipment_type),
    datasets: [
      {
        label: 'Equipment Count',
        data: summary.type_distribution.map(item => item.count),
        backgroundColor: [
          'rgba(255, 99, 132, 0.6)',
          'rgba(54, 162, 235, 0.6)',
          'rgba(255, 206, 86, 0.6)',
          'rgba(75, 192, 192, 0.6)',
          'rgba(153, 102, 255, 0.6)',
          'rgba(255, 159, 64, 0.6)',
        ],
        borderWidth: 1,
      },
    ],
  };

  const parametersData = {
    labels: ['Flowrate', 'Pressure', 'Temperature'],
    datasets: [
      {
        label: 'Average Values',
        data: [
          summary.average_flowrate,
          summary.average_pressure,
          summary.average_temperature,
        ],
        backgroundColor: 'rgba(75, 192, 192, 0.6)',
        borderColor: 'rgba(75, 192, 192, 1)',
        borderWidth: 1,
      },
    ],
  };

  return (
    <div className="dataset-detail-container">
      <div className="detail-header">
        <button onClick={() => navigate('/history')} className="back-btn">
          ← Back
        </button>
        <div className="header-info">
          <h1>{dataset.name}</h1>
          <p className="dataset-meta">
            {summary.total_count} records • Uploaded {new Date(dataset.uploaded_at).toLocaleDateString()}
          </p>
        </div>
        <button onClick={handleDownloadPDF} className="pdf-btn">
          📄 Download PDF
        </button>
      </div>

      <div className="tabs">
        <button
          className={`tab ${activeTab === 'overview' ? 'active' : ''}`}
          onClick={() => setActiveTab('overview')}
        >
          Overview
        </button>
        <button
          className={`tab ${activeTab === 'data' ? 'active' : ''}`}
          onClick={() => setActiveTab('data')}
        >
          Data Table
        </button>
        <button
          className={`tab ${activeTab === 'charts' ? 'active' : ''}`}
          onClick={() => setActiveTab('charts')}
        >
          Charts
        </button>
      </div>

      {activeTab === 'overview' && (
        <div className="overview-content">
          <div className="summary-cards">
            <div className="summary-card">
              <h3>Total Records</h3>
              <p className="summary-value">{summary.total_count}</p>
            </div>
            <div className="summary-card">
              <h3>Avg Flowrate</h3>
              <p className="summary-value">{summary.average_flowrate}</p>
            </div>
            <div className="summary-card">
              <h3>Avg Pressure</h3>
              <p className="summary-value">{summary.average_pressure}</p>
            </div>
            <div className="summary-card">
              <h3>Avg Temperature</h3>
              <p className="summary-value">{summary.average_temperature}</p>
            </div>
          </div>

          <div className="overview-charts">
            <div className="chart-container">
              <h2>Equipment Type Distribution</h2>
              <Pie data={typeDistributionData} />
            </div>
            <div className="chart-container">
              <h2>Average Parameters</h2>
              <Bar data={parametersData} options={{ scales: { y: { beginAtZero: true } } }} />
            </div>
          </div>
        </div>
      )}

      {activeTab === 'data' && (
        <div className="data-table-container">
          <div className="table-wrapper">
            <table className="data-table">
              <thead>
                <tr>
                  <th>Equipment Name</th>
                  <th>Type</th>
                  <th>Flowrate</th>
                  <th>Pressure</th>
                  <th>Temperature</th>
                </tr>
              </thead>
              <tbody>
                {dataset.equipments.map((equipment) => (
                  <tr key={equipment.id}>
                    <td>{equipment.equipment_name}</td>
                    <td><span className="type-badge">{equipment.equipment_type}</span></td>
                    <td>{equipment.flowrate.toFixed(2)}</td>
                    <td>{equipment.pressure.toFixed(2)}</td>
                    <td>{equipment.temperature.toFixed(2)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}

      {activeTab === 'charts' && (
        <div className="charts-content">
          <div className="full-chart">
            <h2>Equipment Type Distribution</h2>
            <div style={{ maxWidth: '600px', margin: '0 auto' }}>
              <Pie data={typeDistributionData} />
            </div>
          </div>
          <div className="full-chart">
            <h2>Average Parameters Comparison</h2>
            <Bar 
              data={parametersData} 
              options={{ 
                responsive: true,
                scales: { 
                  y: { 
                    beginAtZero: true 
                  } 
                } 
              }} 
            />
          </div>
        </div>
      )}
    </div>
  );
}

export default DatasetDetail;
