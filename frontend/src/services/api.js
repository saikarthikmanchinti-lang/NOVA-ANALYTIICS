import axios from 'axios';

const API_BASE_URL = '/api';

const client = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Attach token if present
client.interceptors.request.use((config) => {
  const token = localStorage.getItem('nova_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export const api = {
  // Auth
  login: (username, password) => client.post('/auth/login', { username, password }),
  guestLogin: () => client.post('/auth/guest'),
  getMe: () => client.get('/auth/me'),

  // Datasets
  uploadDataset: (formData) =>
    client.post('/datasets/upload', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    }),
  getSampleDatasets: () => client.get('/datasets/samples'),
  loadSampleDataset: (sampleId) => client.post(`/datasets/load-sample/${sampleId}`),
  getDatasetProfile: (datasetId) => client.get(`/datasets/${datasetId}/profile`),
  getDatasetPreview: (datasetId, limit = 50) => client.get(`/datasets/${datasetId}/preview?limit=${limit}`),

  // AutoML
  detectProblemType: (datasetId, targetCol) =>
    client.post('/automl/detect', { dataset_id: datasetId, target_col: targetCol }),
  trainAutoML: (payload) => client.post('/automl/train', payload),
  getModels: () => client.get('/automl/models'),
  getModelDetails: (modelId) => client.get(`/automl/models/${modelId}`),

  // Predict
  predictSingle: (modelId, inputFeatures) =>
    client.post('/predict/single', { model_id: modelId, input_features: inputFeatures }),
  predictBatch: (modelId, formData) =>
    client.post('/predict/batch', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    }),
  getExportCode: (modelId) => client.get(`/predict/export-code/${modelId}`),
  getModelDownloadUrl: (modelId) => `/api/predict/export-model/${modelId}`,

  // Reports
  getReportInfo: () => client.get('/reports/info'),
  getReportDownloadUrl: () => '/api/reports/download',

  // AI Assistant
  askAI: (query, context) => client.post('/ai/chat', { query, context }),
};

export default api;
