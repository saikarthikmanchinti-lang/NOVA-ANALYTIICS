import React, { createContext, useContext, useState } from 'react';
import api from '../services/api';

const AutoMLContext = createContext(null);

export const AutoMLProvider = ({ children }) => {
  // Current Workflow Step: 1 -> 6
  // 1: Upload Dataset
  // 2: Select Target Column
  // 3: Nova Detects Problem Type
  // 4: Regression / Classification Model Training
  // 5: Accuracy / R² / MAE / RMSE Diagnostics
  // 6: Prediction & Deployment
  const [currentStep, setCurrentStep] = useState(1);

  // Dataset State
  const [dataset, setDataset] = useState(null);
  const [targetCol, setTargetCol] = useState('');
  const [selectedFeatures, setSelectedFeatures] = useState([]);
  
  // Detection State
  const [detection, setDetection] = useState(null);
  const [isDetecting, setIsDetecting] = useState(false);
  const [overrideProblemType, setOverrideProblemType] = useState(null);

  // Training State
  const [isTraining, setIsTraining] = useState(false);
  const [trainingProgress, setTrainingProgress] = useState(0);
  const [trainConfig, setTrainConfig] = useState({
    selectedModel: 'all',
    testSize: 0.2,
    scalerType: 'standard',
  });
  
  // Results State
  const [trainingResults, setTrainingResults] = useState(null);
  const [championModel, setChampionModel] = useState(null);
  const [leaderboard, setLeaderboard] = useState([]);

  // Prediction State
  const [inputValues, setInputValues] = useState({});
  const [predictionResult, setPredictionResult] = useState(null);
  const [isPredicting, setIsPredicting] = useState(false);

  // Helper Actions
  const handleDatasetLoaded = (datasetProfile) => {
    setDataset(datasetProfile);
    setTargetCol('');
    setDetection(null);
    setTrainingResults(null);
    setChampionModel(null);
    setLeaderboard([]);
    setSelectedFeatures(datasetProfile.column_names || []);
    setCurrentStep(2);
  };

  const handleSelectTarget = async (colName) => {
    setTargetCol(colName);
    // Exclude target from features by default
    if (dataset) {
      setSelectedFeatures(dataset.column_names.filter((c) => c !== colName));
    }
    
    // Auto-trigger Nova Detection
    if (dataset && colName) {
      setIsDetecting(true);
      try {
        const res = await api.detectProblemType(dataset.dataset_id, colName);
        setDetection(res.data);
        setOverrideProblemType(res.data.problem_type);
        setCurrentStep(3);
      } catch (err) {
        console.error('Detection error:', err);
      } finally {
        setIsDetecting(false);
      }
    }
  };

  const handleStartTraining = async () => {
    if (!dataset || !targetCol) return;
    setIsTraining(true);
    setTrainingProgress(15);

    // Simulate progressive training updates for slick UX
    const interval = setInterval(() => {
      setTrainingProgress((prev) => {
        if (prev >= 85) {
          clearInterval(interval);
          return 85;
        }
        return prev + 15;
      });
    }, 400);

    try {
      const payload = {
        dataset_id: dataset.dataset_id,
        target_col: targetCol,
        problem_type: overrideProblemType || detection?.problem_type,
        selected_features: selectedFeatures,
        selected_model: trainConfig.selectedModel,
        test_size: parseFloat(trainConfig.testSize),
        scaler_type: trainConfig.scalerType,
      };

      const res = await api.trainAutoML(payload);
      clearInterval(interval);
      setTrainingProgress(100);
      
      setTrainingResults(res.data);
      setChampionModel(res.data.champion);
      setLeaderboard(res.data.leaderboard);

      // Initialize single prediction inputs with medians/defaults
      if (res.data.preprocessing && res.data.preprocessing.feature_metadata) {
        const initialVals = {};
        const meta = res.data.preprocessing.feature_metadata;
        Object.keys(meta).forEach((f) => {
          if (meta[f].type === 'numeric') {
            initialVals[f] = meta[f].median ?? meta[f].mean ?? 0;
          } else {
            initialVals[f] = meta[f].categories?.[0] || 'Unknown';
          }
        });
        setInputValues(initialVals);
      }

      setTimeout(() => {
        setIsTraining(false);
        setCurrentStep(5); // Jump to Accuracy/Metrics
      }, 500);
    } catch (err) {
      clearInterval(interval);
      setIsTraining(false);
      alert(err.response?.data?.detail || 'Training failed. Please check parameters.');
    }
  };

  const handleSinglePredict = async () => {
    if (!trainingResults?.model_id) return;
    setIsPredicting(true);
    try {
      const res = await api.predictSingle(trainingResults.model_id, inputValues);
      setPredictionResult(res.data);
    } catch (err) {
      alert('Prediction failed: ' + (err.response?.data?.detail || err.message));
    } finally {
      setIsPredicting(false);
    }
  };

  const resetWorkflow = () => {
    setCurrentStep(1);
    setDataset(null);
    setTargetCol('');
    setDetection(null);
    setTrainingResults(null);
    setChampionModel(null);
    setLeaderboard([]);
    setPredictionResult(null);
  };

  return (
    <AutoMLContext.Provider
      value={{
        currentStep,
        setCurrentStep,
        dataset,
        targetCol,
        selectedFeatures,
        setSelectedFeatures,
        detection,
        isDetecting,
        overrideProblemType,
        setOverrideProblemType,
        isTraining,
        trainingProgress,
        trainConfig,
        setTrainConfig,
        trainingResults,
        championModel,
        leaderboard,
        inputValues,
        setInputValues,
        predictionResult,
        isPredicting,
        handleDatasetLoaded,
        handleSelectTarget,
        handleStartTraining,
        handleSinglePredict,
        resetWorkflow,
      }}
    >
      {children}
    </AutoMLContext.Provider>
  );
};

export const useAutoML = () => useContext(AutoMLContext);
