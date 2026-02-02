import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { toast } from 'react-toastify';
import { uploadAPI } from '../services/api';
import '../styles/Upload.css';

function Upload() {
  const [file, setFile] = useState(null);
  const [datasetName, setDatasetName] = useState('');
  const [uploading, setUploading] = useState(false);
  const [dragActive, setDragActive] = useState(false);
  const navigate = useNavigate();

  const handleDrag = (e) => {
    e.preventDefault();
    e.stopPropagation();
    if (e.type === 'dragenter' || e.type === 'dragover') {
      setDragActive(true);
    } else if (e.type === 'dragleave') {
      setDragActive(false);
    }
  };

  const handleDrop = (e) => {
    e.preventDefault();
    e.stopPropagation();
    setDragActive(false);
    
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      const uploadedFile = e.dataTransfer.files[0];
      if (uploadedFile.name.endsWith('.csv') || uploadedFile.name.endsWith('.xlsx') || uploadedFile.name.endsWith('.xls')) {
        setFile(uploadedFile);
        if (!datasetName) {
          setDatasetName(uploadedFile.name.replace(/\.[^/.]+$/, ''));
        }
      } else {
        toast.error('Please upload a CSV or Excel file');
      }
    }
  };

  const handleFileChange = (e) => {
    if (e.target.files && e.target.files[0]) {
      const uploadedFile = e.target.files[0];
      setFile(uploadedFile);
      if (!datasetName) {
        setDatasetName(uploadedFile.name.replace(/\.[^/.]+$/, ''));
      }
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (!file) {
      toast.error('Please select a file to upload');
      return;
    }

    setUploading(true);

    try {
      const formData = new FormData();
      formData.append('file', file);
      formData.append('name', datasetName || file.name);

      const response = await uploadAPI.uploadCSV(formData);
      toast.success('File uploaded successfully!');
      navigate(`/dataset/${response.data.dataset.id}`);
    } catch (error) {
      console.error('Upload error:', error);
      toast.error(error.response?.data?.error || 'Upload failed. Please try again.');
    } finally {
      setUploading(false);
    }
  };

  return (
    <div className="upload-container">
      <div className="upload-card">
        <h1>Upload Dataset</h1>
        <p className="upload-description">
          Upload a CSV or Excel file containing chemical equipment data
        </p>

        <form onSubmit={handleSubmit} className="upload-form">
          <div className="form-group">
            <label htmlFor="datasetName">Dataset Name</label>
            <input
              type="text"
              id="datasetName"
              value={datasetName}
              onChange={(e) => setDatasetName(e.target.value)}
              placeholder="Enter dataset name"
              required
            />
          </div>

          <div
            className={`file-drop-zone ${dragActive ? 'drag-active' : ''} ${file ? 'has-file' : ''}`}
            onDragEnter={handleDrag}
            onDragLeave={handleDrag}
            onDragOver={handleDrag}
            onDrop={handleDrop}
          >
            <input
              type="file"
              id="fileInput"
              accept=".csv,.xlsx,.xls"
              onChange={handleFileChange}
              style={{ display: 'none' }}
            />
            
            {file ? (
              <div className="file-info">
                <div className="file-icon">📄</div>
                <div className="file-details">
                  <p className="file-name">{file.name}</p>
                  <p className="file-size">{(file.size / 1024).toFixed(2)} KB</p>
                </div>
                <button
                  type="button"
                  onClick={() => setFile(null)}
                  className="remove-file-btn"
                >
                  ✕
                </button>
              </div>
            ) : (
              <>
                <div className="upload-icon">📁</div>
                <p className="upload-text">Drag and drop your file here</p>
                <p className="upload-subtext">or</p>
                <label htmlFor="fileInput" className="file-select-btn">
                  Browse Files
                </label>
                <p className="file-requirements">Accepts CSV, XLS, XLSX files</p>
              </>
            )}
          </div>

          <div className="file-format-info">
            <h3>Required CSV Format:</h3>
            <div className="format-example">
              <code>Equipment Name, Type, Flowrate, Pressure, Temperature</code>
            </div>
          </div>

          <button
            type="submit"
            className="upload-btn"
            disabled={uploading || !file}
          >
            {uploading ? 'Uploading...' : 'Upload Dataset'}
          </button>
        </form>
      </div>
    </div>
  );
}

export default Upload;
