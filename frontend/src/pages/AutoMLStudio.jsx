import React, { useState, useEffect, useRef } from 'react';
import {
  Upload,
  Target,
  Cpu,
  Play,
  BarChart3,
  Sparkles,
  ArrowRight,
  ArrowLeft,
  CheckCircle2,
  RefreshCw,
  FileSpreadsheet,
  AlertCircle,
  Database,
  Layers,
  Award,
  Download,
  Code2,
  Check,
  Copy,
} from 'lucide-react';
import confetti from 'canvas-confetti';
import { useAutoML } from '../context/AutoMLContext';
import api from '../services/api';
import StepWizard from '../components/StepWizard';
import MetricCard from '../components/MetricCard';
import ConfusionMatrixChart from '../components/Charts/ConfusionMatrixChart';
import RocCurveChart from '../components/Charts/RocCurveChart';
import ActualVsPredictedChart from '../components/Charts/ActualVsPredictedChart';
import ResidualsChart from '../components/Charts/ResidualsChart';
import FeatureImportanceChart from '../components/Charts/FeatureImportanceChart';

const AutoMLStudio = () => {
  const {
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
  } = useAutoML();

  const [sampleDatasets, setSampleDatasets] = useState([]);
  const [loadingSample, setLoadingSample] = useState(false);
  const [uploadError, setUploadError] = useState('');
  const [exportCode, setExportCode] = useState('');
  const [copiedCode, setCopiedCode] = useState(false);
  const [batchFile, setBatchFile] = useState(null);
  const [batchResult, setBatchResult] = useState(null);
  const [isBatchRunning, setIsBatchRunning] = useState(false);
  const fileInputRef = useRef(null);

  useEffect(() => {
    const fetchSamples = async () => {
      try {
        const res = await api.getSampleDatasets();
        setSampleDatasets(res.data.samples || []);
      } catch (err) {
        console.error('Error loading samples:', err);
      }
    };
    fetchSamples();
  }, []);

  // Trigger celebratory confetti when champion model is found
  useEffect(() => {
    if (currentStep === 5 && championModel) {
      confetti({
        particleCount: 60,
        spread: 70,
        origin: { y: 0.6 },
        colors: ['#06b6d4', '#8b5cf6', '#3b82f6', '#10b981'],
      });
    }
  }, [currentStep, championModel]);

  const handleFileUpload = async (e) => {
    const file = e.target.files?.[0];
    if (!file) return;

    const formData = new FormData();
    formData.append('file', file);

    setUploadError('');
    try {
      const res = await api.uploadDataset(formData);
      handleDatasetLoaded(res.data);
    } catch (err) {
      setUploadError(err.response?.data?.detail || 'Failed to upload dataset.');
    }
  };

  const handleLoadSample = async (sampleId) => {
    setLoadingSample(true);
    setUploadError('');
    try {
      const res = await api.loadSampleDataset(sampleId);
      handleDatasetLoaded(res.data);
    } catch (err) {
      setUploadError(err.response?.data?.detail || 'Failed to load sample dataset.');
    } finally {
      setLoadingSample(false);
    }
  };

  const handleFetchExportCode = async () => {
    if (!trainingResults?.model_id) return;
    try {
      const res = await api.getExportCode(trainingResults.model_id);
      setExportCode(res.data.code);
    } catch (err) {
      console.error(err);
    }
  };

  const handleBatchPredict = async () => {
    if (!batchFile || !trainingResults?.model_id) return;
    setIsBatchRunning(true);
    const formData = new FormData();
    formData.append('model_id', trainingResults.model_id);
    formData.append('file', batchFile);

    try {
      const res = await api.predictBatch(trainingResults.model_id, formData);
      setBatchResult(res.data);
    } catch (err) {
      alert(err.response?.data?.detail || 'Batch prediction failed.');
    } finally {
      setIsBatchRunning(false);
    }
  };

  return (
    <div className="w-full max-w-7xl mx-auto space-y-6">
      {/* 6-Step Workflow Navigation Wizard */}
      <StepWizard />

      {/* ================= STEP 1: UPLOAD DATASET ================= */}
      {currentStep === 1 && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
            <div>
              <h2 className="text-2xl font-black tracking-tight text-white flex items-center gap-2.5">
                <Upload className="w-6 h-6 text-cyan-400" />
                Upload Dataset
              </h2>
              <p className="text-sm text-slate-400">
                Upload your CSV / Excel tabular data, or select a pre-configured sample dataset to start the AutoML pipeline.
              </p>
            </div>
          </div>

          {/* Upload Dropzone */}
          <div
            onClick={() => fileInputRef.current?.click()}
            className="border-2 border-dashed border-slate-700/80 hover:border-cyan-500/80 bg-slate-900/40 hover:bg-slate-900/70 transition-all rounded-3xl p-10 flex flex-col items-center justify-center cursor-pointer group shadow-xl"
          >
            <input
              type="file"
              ref={fileInputRef}
              onChange={handleFileUpload}
              accept=".csv,.xlsx,.xls,.json"
              className="hidden"
            />
            <div className="w-16 h-16 rounded-2xl bg-cyan-500/10 border border-cyan-500/30 flex items-center justify-center text-cyan-400 group-hover:scale-110 group-hover:bg-cyan-500/20 transition-all mb-4 shadow-lg shadow-cyan-500/10">
              <Upload className="w-8 h-8" />
            </div>
            <h3 className="text-lg font-bold text-white mb-1 group-hover:text-cyan-300 transition-colors">
              Drop your tabular dataset here, or click to browse
            </h3>
            <p className="text-xs text-slate-400 mb-3">Supports CSV, Excel (.xlsx, .xls), and JSON</p>
            <span className="text-xs font-semibold px-3 py-1 rounded-full bg-slate-800 text-slate-300 border border-slate-700">
              Auto-detects missing values, types, and cardinality
            </span>
          </div>

          {uploadError && (
            <div className="p-4 rounded-xl bg-rose-500/10 border border-rose-500/30 text-rose-300 text-sm flex items-center gap-2">
              <AlertCircle className="w-5 h-5 flex-shrink-0" />
              <span>{uploadError}</span>
            </div>
          )}

          {/* 1-Click Built-in Sample Datasets */}
          <div>
            <div className="flex items-center justify-between mb-4">
              <div className="flex items-center gap-2">
                <Database className="w-4 h-4 text-purple-400" />
                <h3 className="text-base font-bold text-white">Pre-Loaded Benchmark Datasets</h3>
              </div>
              <span className="text-xs text-slate-400">1-Click Instant Testing</span>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
              {sampleDatasets.map((sample) => (
                <div
                  key={sample.id}
                  onClick={() => handleLoadSample(sample.id)}
                  className="bg-slate-900/60 hover:bg-slate-800/80 border border-slate-800 hover:border-cyan-500/50 rounded-2xl p-5 cursor-pointer transition-all duration-300 flex flex-col justify-between group shadow-lg"
                >
                  <div>
                    <div className="flex items-center justify-between mb-2">
                      <span className="text-[10px] font-mono px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/30 font-semibold">
                        {sample.task}
                      </span>
                      <span className="text-xs text-slate-400 font-mono">
                        {sample.rows} rows × {sample.cols} cols
                      </span>
                    </div>
                    <h4 className="text-sm font-bold text-white group-hover:text-cyan-300 transition-colors mb-1.5">
                      {sample.name}
                    </h4>
                    <p className="text-xs text-slate-400 line-clamp-2 mb-3">{sample.description}</p>
                  </div>

                  <button className="w-full mt-2 py-2 rounded-xl bg-slate-800 group-hover:bg-cyan-500 text-slate-300 group-hover:text-slate-950 font-bold text-xs flex items-center justify-center gap-2 transition-all">
                    <span>Load Dataset</span>
                    <ArrowRight className="w-3.5 h-3.5" />
                  </button>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* ================= STEP 2: SELECT TARGET COLUMN ================= */}
      {currentStep === 2 && dataset && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
            <div>
              <h2 className="text-2xl font-black tracking-tight text-white flex items-center gap-2.5">
                <Target className="w-6 h-6 text-cyan-400" />
                Select Target Column ($y$)
              </h2>
              <p className="text-sm text-slate-400">
                Choose the column you wish Nova to predict. Nova will analyze its distribution and determine the problem type.
              </p>
            </div>
            <button
              onClick={() => setCurrentStep(1)}
              className="px-3.5 py-1.5 rounded-xl bg-slate-800 text-slate-300 hover:text-white text-xs font-semibold flex items-center gap-1.5 self-start"
            >
              <ArrowLeft className="w-4 h-4" />
              <span>Change Dataset</span>
            </button>
          </div>

          {/* Dataset Metrics Header */}
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
            <MetricCard title="Total Records" value={dataset.total_rows} subtitle="Data points" icon={Database} />
            <MetricCard title="Features" value={dataset.total_cols} subtitle="Total columns" icon={Layers} color="purple" />
            <MetricCard
              title="Missing Data"
              value={`${dataset.missing_percentage}%`}
              subtitle={`${dataset.missing_cells} cells`}
              icon={AlertCircle}
              color={dataset.missing_percentage > 5 ? 'rose' : 'emerald'}
            />
            <MetricCard
              title="Memory Usage"
              value={`${dataset.memory_usage_kb} KB`}
              subtitle="Optimized schema"
              icon={Cpu}
              color="blue"
            />
          </div>

          {/* Target Selector Grid */}
          <div className="bg-slate-900/60 border border-slate-800/80 rounded-2xl p-6 shadow-xl space-y-4">
            <h3 className="text-sm font-bold text-white uppercase tracking-wider">
              Available Columns ({dataset.column_names.length}) — Click to Select Target:
            </h3>

            <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-3">
              {dataset.columns.map((col) => {
                const isSelected = targetCol === col.name;

                return (
                  <div
                    key={col.name}
                    onClick={() => handleSelectTarget(col.name)}
                    className={`p-4 rounded-xl border cursor-pointer transition-all duration-200 flex flex-col justify-between ${
                      isSelected
                        ? 'bg-cyan-500/20 border-cyan-500 shadow-lg shadow-cyan-500/20 ring-1 ring-cyan-400'
                        : 'bg-slate-800/40 hover:bg-slate-800/90 border-slate-700/60'
                    }`}
                  >
                    <div>
                      <div className="flex items-center justify-between mb-1.5">
                        <span className="font-mono text-xs font-bold text-white truncate max-w-[140px]">
                          {col.name}
                        </span>
                        <span
                          className={`text-[10px] font-mono px-1.5 py-0.5 rounded font-semibold ${
                            col.is_numeric
                              ? 'bg-blue-500/20 text-blue-300 border border-blue-500/30'
                              : 'bg-purple-500/20 text-purple-300 border border-purple-500/30'
                          }`}
                        >
                          {col.dtype}
                        </span>
                      </div>

                      <div className="text-[11px] text-slate-400 space-y-0.5">
                        <div>Unique: <span className="text-slate-200 font-mono">{col.unique_count}</span></div>
                        <div>Missing: <span className="text-slate-200 font-mono">{col.missing_percent}%</span></div>
                      </div>
                    </div>

                    <div className="mt-3 pt-2 border-t border-slate-700/40 flex items-center justify-between">
                      <span className="text-[10px] text-slate-400">Sample:</span>
                      <span className="text-[10px] font-mono text-cyan-300 truncate max-w-[120px]">
                        {col.sample_values?.slice(0, 2).join(', ') || '—'}
                      </span>
                    </div>
                  </div>
                );
              })}
            </div>
          </div>
        </div>
      )}

      {/* ================= STEP 3: NOVA DETECTS PROBLEM TYPE ================= */}
      {currentStep === 3 && detection && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
            <div>
              <h2 className="text-2xl font-black tracking-tight text-white flex items-center gap-2.5">
                <Cpu className="w-6 h-6 text-cyan-400 animate-pulse" />
                Nova Problem Type Detection
              </h2>
              <p className="text-sm text-slate-400">
                Nova has analyzed target variable <span className="font-mono font-bold text-cyan-300">{targetCol}</span> and detected the optimal machine learning problem type.
              </p>
            </div>
            <button
              onClick={() => setCurrentStep(2)}
              className="px-3.5 py-1.5 rounded-xl bg-slate-800 text-slate-300 hover:text-white text-xs font-semibold flex items-center gap-1.5 self-start"
            >
              <ArrowLeft className="w-4 h-4" />
              <span>Change Target</span>
            </button>
          </div>

          {/* AI Detection Banner Card */}
          <div className="bg-gradient-to-r from-slate-900 via-slate-850 to-slate-900 border border-cyan-500/40 rounded-3xl p-6 md:p-8 shadow-2xl relative overflow-hidden">
            <div className="absolute top-0 right-0 w-80 h-80 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none" />

            <div className="flex flex-col lg:flex-row items-start lg:items-center justify-between gap-6 relative z-10">
              <div className="space-y-3">
                <div className="flex items-center gap-3">
                  <span className="text-xs font-mono font-bold px-3 py-1 rounded-full bg-cyan-500/20 text-cyan-300 border border-cyan-500/40">
                    Auto-Detected Problem Type
                  </span>
                  <span className="text-xs font-mono font-bold px-3 py-1 rounded-full bg-emerald-500/20 text-emerald-300 border border-emerald-500/40">
                    {detection.confidence}% Confidence
                  </span>
                </div>

                <h3 className="text-3xl font-black text-white tracking-tight">
                  {detection.display_type}
                </h3>

                <ul className="space-y-1.5 text-sm text-slate-300">
                  {detection.reasons.map((r, idx) => (
                    <li key={idx} className="flex items-start gap-2">
                      <CheckCircle2 className="w-4 h-4 text-cyan-400 mt-0.5 flex-shrink-0" />
                      <span>{r}</span>
                    </li>
                  ))}
                </ul>
              </div>

              {/* Target Quick Stats */}
              <div className="bg-slate-950/80 border border-slate-800 rounded-2xl p-5 min-w-[280px] space-y-3">
                <div className="text-xs font-bold text-slate-400 uppercase tracking-wider">
                  Target Variable Stats
                </div>
                <div className="grid grid-cols-2 gap-3 text-xs">
                  <div>
                    <span className="text-slate-400">Total Valid:</span>
                    <p className="text-white font-mono font-bold">{detection.target_stats.count}</p>
                  </div>
                  <div>
                    <span className="text-slate-400">Unique Values:</span>
                    <p className="text-cyan-400 font-mono font-bold">{detection.target_stats.unique_count}</p>
                  </div>
                  {detection.target_stats.mean !== null && (
                    <div>
                      <span className="text-slate-400">Mean Value:</span>
                      <p className="text-white font-mono font-bold">{detection.target_stats.mean}</p>
                    </div>
                  )}
                  {detection.target_stats.std !== null && (
                    <div>
                      <span className="text-slate-400">Std Deviation:</span>
                      <p className="text-white font-mono font-bold">{detection.target_stats.std}</p>
                    </div>
                  )}
                </div>
              </div>
            </div>

            {/* Manual Override & Next Action */}
            <div className="mt-8 pt-6 border-t border-slate-800 flex flex-col sm:flex-row items-center justify-between gap-4">
              <div className="flex items-center gap-3 text-xs text-slate-300">
                <span>Override Detected Type:</span>
                <select
                  value={overrideProblemType || detection.problem_type}
                  onChange={(e) => setOverrideProblemType(e.target.value)}
                  className="bg-slate-800 border border-slate-700 rounded-lg px-3 py-1.5 text-white font-semibold focus:outline-none focus:border-cyan-500"
                >
                  <option value="regression">Regression (Continuous Numerical)</option>
                  <option value="binary_classification">Binary Classification (2 Classes)</option>
                  <option value="multiclass_classification">Multi-Class Classification (&gt;2 Classes)</option>
                </select>
              </div>

              <button
                onClick={() => setCurrentStep(4)}
                className="w-full sm:w-auto px-6 py-3 rounded-xl bg-gradient-to-r from-cyan-500 to-blue-600 hover:from-cyan-400 hover:to-blue-500 text-slate-950 font-bold text-sm flex items-center justify-center gap-2 shadow-lg shadow-cyan-500/25 transition-all"
              >
                <span>Proceed to Model Training</span>
                <ArrowRight className="w-4 h-4" />
              </button>
            </div>
          </div>
        </div>
      )}

      {/* ================= STEP 4: CONFIGURE & TRAIN MODEL ================= */}
      {currentStep === 4 && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
            <div>
              <h2 className="text-2xl font-black tracking-tight text-white flex items-center gap-2.5">
                <Play className="w-6 h-6 text-cyan-400" />
                Train AutoML Models
              </h2>
              <p className="text-sm text-slate-400">
                Train and benchmark multiple candidate machine learning algorithms simultaneously to discover the champion model.
              </p>
            </div>
            <button
              onClick={() => setCurrentStep(3)}
              className="px-3.5 py-1.5 rounded-xl bg-slate-800 text-slate-300 hover:text-white text-xs font-semibold flex items-center gap-1.5 self-start"
            >
              <ArrowLeft className="w-4 h-4" />
              <span>Back to Detection</span>
            </button>
          </div>

          {/* Training Configuration Grid */}
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            {/* Algorithm Pool Selection */}
            <div className="bg-slate-900/60 border border-slate-800/80 rounded-2xl p-6 shadow-xl space-y-4">
              <h3 className="text-sm font-bold text-white uppercase tracking-wider">
                1. Algorithm Selection
              </h3>

              <div className="space-y-2">
                <label
                  onClick={() => setTrainConfig({ ...trainConfig, selectedModel: 'all' })}
                  className={`flex items-center justify-between p-3 rounded-xl border cursor-pointer transition-all ${
                    trainConfig.selectedModel === 'all'
                      ? 'bg-cyan-500/20 border-cyan-500 text-white'
                      : 'bg-slate-800/50 border-slate-700/60 text-slate-300'
                  }`}
                >
                  <div className="flex items-center gap-2.5">
                    <Award className="w-4 h-4 text-cyan-400" />
                    <span className="text-xs font-bold">AutoML Full Benchmark (All Models)</span>
                  </div>
                  <span className="text-[10px] font-mono px-2 py-0.5 rounded bg-cyan-500/20 text-cyan-300">
                    Recommended
                  </span>
                </label>

                {detection?.recommended_algorithms.map((algo, i) => (
                  <div
                    key={i}
                    className="flex items-center gap-2 px-3 py-2 text-xs text-slate-400 bg-slate-950/40 rounded-lg border border-slate-800/60"
                  >
                    <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400" />
                    <span>{algo}</span>
                  </div>
                ))}
              </div>
            </div>

            {/* Preprocessing & Split Config */}
            <div className="bg-slate-900/60 border border-slate-800/80 rounded-2xl p-6 shadow-xl space-y-4">
              <h3 className="text-sm font-bold text-white uppercase tracking-wider">
                2. Validation & Preprocessing
              </h3>

              <div className="space-y-3 text-xs">
                <div>
                  <label className="text-slate-400 font-semibold mb-1 block">
                    Train / Test Split Ratio:
                  </label>
                  <select
                    value={trainConfig.testSize}
                    onChange={(e) => setTrainConfig({ ...trainConfig, testSize: e.target.value })}
                    className="w-full bg-slate-800 border border-slate-700 rounded-xl px-3 py-2 text-white font-semibold"
                  >
                    <option value="0.2">80% Train / 20% Test (Standard)</option>
                    <option value="0.25">75% Train / 25% Test</option>
                    <option value="0.3">70% Train / 30% Test</option>
                    <option value="0.15">85% Train / 15% Test</option>
                  </select>
                </div>

                <div>
                  <label className="text-slate-400 font-semibold mb-1 block">
                    Numerical Feature Scaling:
                  </label>
                  <select
                    value={trainConfig.scalerType}
                    onChange={(e) => setTrainConfig({ ...trainConfig, scalerType: e.target.value })}
                    className="w-full bg-slate-800 border border-slate-700 rounded-xl px-3 py-2 text-white font-semibold"
                  >
                    <option value="standard">StandardScaler (Zero Mean, Unit Variance)</option>
                    <option value="minmax">MinMaxScaler ([0, 1] Range)</option>
                    <option value="robust">RobustScaler (Median / IQR Outlier-Resistant)</option>
                  </select>
                </div>

                <div className="pt-2 text-[11px] text-slate-400 bg-slate-950/60 p-3 rounded-xl border border-slate-800">
                  ⚡ Categorical features are automatically imputed and One-Hot Encoded with unknown category handling.
                </div>
              </div>
            </div>

            {/* Launch AutoML Card */}
            <div className="bg-gradient-to-b from-slate-900 to-slate-950 border border-cyan-500/30 rounded-2xl p-6 shadow-xl flex flex-col justify-between">
              <div>
                <h3 className="text-sm font-bold text-white uppercase tracking-wider mb-2">
                  3. Execution Engine
                </h3>
                <p className="text-xs text-slate-400 mb-4">
                  Nova will cross-validate each model, calculate performance metrics, rank the leaderboard, and save the serialized champion artifact.
                </p>
              </div>

              <div className="space-y-3">
                {isTraining ? (
                  <div className="space-y-2">
                    <div className="flex justify-between text-xs text-cyan-300 font-semibold">
                      <span className="flex items-center gap-1.5">
                        <RefreshCw className="w-3.5 h-3.5 animate-spin" />
                        Training Candidate Models...
                      </span>
                      <span>{trainingProgress}%</span>
                    </div>
                    <div className="w-full bg-slate-800 h-2.5 rounded-full overflow-hidden">
                      <div
                        className="bg-gradient-to-r from-cyan-500 to-purple-500 h-full transition-all duration-300"
                        style={{ width: `${trainingProgress}%` }}
                      />
                    </div>
                  </div>
                ) : (
                  <button
                    onClick={handleStartTraining}
                    className="w-full py-3.5 rounded-xl bg-gradient-to-r from-cyan-500 via-blue-600 to-purple-600 hover:brightness-110 text-white font-bold text-sm flex items-center justify-center gap-2 shadow-xl shadow-cyan-500/20 transition-all cursor-pointer"
                  >
                    <Play className="w-4 h-4 fill-white" />
                    <span>Train Nova AutoML Pipeline</span>
                  </button>
                )}
              </div>
            </div>
          </div>
        </div>
      )}

      {/* ================= STEP 5: ACCURACY / R² / MAE / RMSE DIAGNOSTICS ================= */}
      {currentStep === 5 && trainingResults && championModel && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
            <div>
              <div className="flex items-center gap-2.5">
                <h2 className="text-2xl font-black tracking-tight text-white">
                  Model Evaluation & Diagnostics
                </h2>
                <span className="text-xs font-mono font-bold px-2.5 py-0.5 rounded-full bg-emerald-500/20 text-emerald-300 border border-emerald-500/40">
                  Champion: {championModel.model_name}
                </span>
              </div>
              <p className="text-sm text-slate-400">
                Evaluation results across test set. Diagnostic charts, error metrics, and leaderboard comparison.
              </p>
            </div>

            <div className="flex items-center gap-2">
              <button
                onClick={() => setCurrentStep(6)}
                className="px-5 py-2 rounded-xl bg-gradient-to-r from-cyan-500 to-blue-600 hover:from-cyan-400 hover:to-blue-500 text-slate-950 font-bold text-xs flex items-center gap-1.5 shadow-lg shadow-cyan-500/20"
              >
                <span>Proceed to Predictions</span>
                <ArrowRight className="w-4 h-4" />
              </button>
            </div>
          </div>

          {/* Primary Metric KPI Cards */}
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
            {trainingResults.problem_type === 'regression' ? (
              <>
                <MetricCard
                  title="R² Score (Variance Explained)"
                  value={championModel.metrics.r2_score}
                  subtitle="Higher is better (Max 1.0)"
                  icon={Award}
                  color="cyan"
                  badge="Primary Metric"
                />
                <MetricCard
                  title="MAE (Mean Absolute Error)"
                  value={championModel.metrics.mae}
                  subtitle="Average deviation in target units"
                  icon={BarChart3}
                  color="purple"
                />
                <MetricCard
                  title="RMSE (Root Mean Squared Error)"
                  value={championModel.metrics.rmse}
                  subtitle="Penalizes large outliers"
                  icon={Cpu}
                  color="amber"
                />
                <MetricCard
                  title="Training Duration"
                  value={`${championModel.train_duration_ms} ms`}
                  subtitle="Convergence latency"
                  icon={RefreshCw}
                  color="emerald"
                />
              </>
            ) : (
              <>
                <MetricCard
                  title="Accuracy Score"
                  value={`${championModel.metrics.accuracy}%`}
                  subtitle="Correct predictions percentage"
                  icon={Award}
                  color="cyan"
                  badge="Primary Metric"
                />
                <MetricCard
                  title="F1-Score (Weighted)"
                  value={championModel.metrics.f1_weighted}
                  subtitle="Harmonic precision & recall"
                  icon={BarChart3}
                  color="purple"
                />
                <MetricCard
                  title="ROC-AUC Score"
                  value={championModel.metrics.roc_auc !== null ? championModel.metrics.roc_auc : 'N/A'}
                  subtitle="Area under ROC curve"
                  icon={Cpu}
                  color="emerald"
                />
                <MetricCard
                  title="Training Duration"
                  value={`${championModel.train_duration_ms} ms`}
                  subtitle="Convergence latency"
                  icon={RefreshCw}
                  color="blue"
                />
              </>
            )}
          </div>

          {/* Visual Diagnostics Grid */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            {/* Chart 1: Actual vs Predicted (Regression) OR Confusion Matrix (Classification) */}
            <div className="bg-slate-900/70 border border-slate-800/90 rounded-2xl p-6 shadow-xl">
              <h3 className="text-sm font-bold text-white uppercase tracking-wider mb-4 flex items-center gap-2">
                <BarChart3 className="w-4 h-4 text-cyan-400" />
                {trainingResults.problem_type === 'regression'
                  ? 'Actual vs. Predicted Fit Line'
                  : 'Confusion Matrix Heatmap'}
              </h3>
              {trainingResults.problem_type === 'regression' ? (
                <ActualVsPredictedChart actualVsPredicted={championModel.actual_vs_predicted} />
              ) : (
                <ConfusionMatrixChart confusionMatrix={championModel.confusion_matrix} />
              )}
            </div>

            {/* Chart 2: Residuals (Regression) OR ROC Curve / Class Metrics (Classification) */}
            <div className="bg-slate-900/70 border border-slate-800/90 rounded-2xl p-6 shadow-xl">
              <h3 className="text-sm font-bold text-white uppercase tracking-wider mb-4 flex items-center gap-2">
                <Cpu className="w-4 h-4 text-purple-400" />
                {trainingResults.problem_type === 'regression'
                  ? 'Residual Error Distribution'
                  : 'ROC Curve & Sensitivity'}
              </h3>
              {trainingResults.problem_type === 'regression' ? (
                <ResidualsChart residuals={championModel.residuals} />
              ) : (
                <RocCurveChart
                  rocCurve={championModel.roc_curve}
                  aucScore={championModel.metrics.roc_auc}
                />
              )}
            </div>
          </div>

          {/* Feature Importance & Model Leaderboard */}
          <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
            {/* Feature Importance */}
            <div className="bg-slate-900/70 border border-slate-800/90 rounded-2xl p-6 shadow-xl lg:col-span-1">
              <h3 className="text-sm font-bold text-white uppercase tracking-wider mb-4 flex items-center gap-2">
                <Sparkles className="w-4 h-4 text-amber-400" />
                Feature Importance Ranking
              </h3>
              <FeatureImportanceChart featureImportance={championModel.feature_importance} />
            </div>

            {/* AutoML Model Leaderboard Table */}
            <div className="bg-slate-900/70 border border-slate-800/90 rounded-2xl p-6 shadow-xl lg:col-span-2 overflow-x-auto">
              <h3 className="text-sm font-bold text-white uppercase tracking-wider mb-4 flex items-center justify-between">
                <span className="flex items-center gap-2">
                  <Award className="w-4 h-4 text-cyan-400" />
                  AutoML Multi-Model Leaderboard
                </span>
                <span className="text-xs text-slate-400 font-mono">
                  {leaderboard.length} Algorithms Tested
                </span>
              </h3>

              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-semibold">
                    <th className="py-2.5 px-3">Rank</th>
                    <th className="py-2.5 px-3">Algorithm</th>
                    {trainingResults.problem_type === 'regression' ? (
                      <>
                        <th className="py-2.5 px-3">R² Score</th>
                        <th className="py-2.5 px-3">MAE</th>
                        <th className="py-2.5 px-3">RMSE</th>
                      </>
                    ) : (
                      <>
                        <th className="py-2.5 px-3">Accuracy</th>
                        <th className="py-2.5 px-3">F1-Score</th>
                        <th className="py-2.5 px-3">Precision</th>
                      </>
                    )}
                    <th className="py-2.5 px-3">Duration</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60">
                  {leaderboard.map((m, idx) => {
                    const isChampion = idx === 0;

                    return (
                      <tr
                        key={m.model_key}
                        className={`hover:bg-slate-800/40 transition-colors ${
                          isChampion ? 'bg-cyan-500/10 font-semibold' : ''
                        }`}
                      >
                        <td className="py-3 px-3">
                          {isChampion ? (
                            <span className="text-xs font-mono font-bold px-2 py-0.5 rounded bg-cyan-500 text-slate-950">
                              🏆 #1
                            </span>
                          ) : (
                            <span className="font-mono text-slate-400">#{idx + 1}</span>
                          )}
                        </td>
                        <td className="py-3 px-3 text-white font-medium flex items-center gap-2">
                          <span>{m.model_name}</span>
                          {isChampion && (
                            <span className="text-[10px] text-cyan-400 font-bold uppercase tracking-wider">
                              Champion
                            </span>
                          )}
                        </td>
                        {trainingResults.problem_type === 'regression' ? (
                          <>
                            <td className="py-3 px-3 font-mono text-cyan-300">{m.metrics.r2_score}</td>
                            <td className="py-3 px-3 font-mono text-slate-300">{m.metrics.mae}</td>
                            <td className="py-3 px-3 font-mono text-slate-300">{m.metrics.rmse}</td>
                          </>
                        ) : (
                          <>
                            <td className="py-3 px-3 font-mono text-cyan-300">{m.metrics.accuracy}%</td>
                            <td className="py-3 px-3 font-mono text-slate-300">{m.metrics.f1_weighted}</td>
                            <td className="py-3 px-3 font-mono text-slate-300">{m.metrics.precision_weighted}</td>
                          </>
                        )}
                        <td className="py-3 px-3 font-mono text-slate-400">{m.train_duration_ms} ms</td>
                      </tr>
                    );
                  })}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}

      {/* ================= STEP 6: LIVE PREDICTION & INFERENCE ENGINE ================= */}
      {currentStep === 6 && trainingResults && (
        <div className="space-y-6">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
            <div>
              <h2 className="text-2xl font-black tracking-tight text-white flex items-center gap-2.5">
                <Sparkles className="w-6 h-6 text-cyan-400" />
                Live Prediction & Inference Center
              </h2>
              <p className="text-sm text-slate-400">
                Generate real-time predictions using the champion{' '}
                <span className="font-bold text-cyan-300">{championModel.model_name}</span> pipeline.
              </p>
            </div>

            <div className="flex items-center gap-2">
              <button
                onClick={() => setCurrentStep(5)}
                className="px-3.5 py-1.5 rounded-xl bg-slate-800 text-slate-300 hover:text-white text-xs font-semibold flex items-center gap-1.5"
              >
                <ArrowLeft className="w-4 h-4" />
                <span>Diagnostics</span>
              </button>
              <button
                onClick={resetWorkflow}
                className="px-3.5 py-1.5 rounded-xl bg-rose-500/20 text-rose-300 border border-rose-500/30 hover:bg-rose-500/30 text-xs font-semibold flex items-center gap-1.5"
              >
                <RefreshCw className="w-4 h-4" />
                <span>New Experiment</span>
              </button>
            </div>
          </div>

          <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
            {/* Interactive Feature Input Form */}
            <div className="bg-slate-900/70 border border-slate-800/90 rounded-2xl p-6 shadow-xl lg:col-span-2 space-y-4">
              <h3 className="text-sm font-bold text-white uppercase tracking-wider flex items-center justify-between">
                <span>Interactive Feature Inputs</span>
                <span className="text-xs text-slate-400 font-mono">
                  {Object.keys(inputValues).length} Features
                </span>
              </h3>

              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                {trainingResults.preprocessing?.feature_metadata &&
                  Object.entries(trainingResults.preprocessing.feature_metadata).map(
                    ([feat, meta]) => {
                      if (meta.type === 'numeric') {
                        return (
                          <div key={feat} className="space-y-1.5">
                            <div className="flex justify-between text-xs">
                              <label className="font-mono text-slate-300 font-medium">{feat}</label>
                              <span className="font-mono text-cyan-400 text-[11px]">
                                Val: {inputValues[feat] ?? meta.median}
                              </span>
                            </div>
                            <input
                              type="number"
                              value={inputValues[feat] ?? meta.median}
                              onChange={(e) =>
                                setInputValues({
                                  ...inputValues,
                                  [feat]: parseFloat(e.target.value) || 0,
                                })
                              }
                              className="w-full bg-slate-950/80 border border-slate-800 focus:border-cyan-500 rounded-xl px-3 py-2 text-sm text-white font-mono focus:outline-none"
                            />
                          </div>
                        );
                      } else {
                        return (
                          <div key={feat} className="space-y-1.5">
                            <label className="font-mono text-xs text-slate-300 font-medium block">
                              {feat}
                            </label>
                            <select
                              value={inputValues[feat] ?? meta.categories?.[0]}
                              onChange={(e) =>
                                setInputValues({
                                  ...inputValues,
                                  [feat]: e.target.value,
                                })
                              }
                              className="w-full bg-slate-950/80 border border-slate-800 focus:border-cyan-500 rounded-xl px-3 py-2 text-sm text-white focus:outline-none"
                            >
                              {meta.categories?.map((cat) => (
                                <option key={cat} value={cat}>
                                  {cat}
                                </option>
                              ))}
                            </select>
                          </div>
                        );
                      }
                    }
                  )}
              </div>

              <button
                onClick={handleSinglePredict}
                disabled={isPredicting}
                className="w-full mt-4 py-3 rounded-xl bg-gradient-to-r from-cyan-500 to-blue-600 hover:from-cyan-400 hover:to-blue-500 text-slate-950 font-bold text-sm flex items-center justify-center gap-2 shadow-lg shadow-cyan-500/20 transition-all cursor-pointer"
              >
                {isPredicting ? (
                  <>
                    <RefreshCw className="w-4 h-4 animate-spin" />
                    <span>Predicting...</span>
                  </>
                ) : (
                  <>
                    <Sparkles className="w-4 h-4" />
                    <span>Run Real-Time Prediction</span>
                  </>
                )}
              </button>
            </div>

            {/* Live Prediction Output Card */}
            <div className="space-y-6">
              <div className="bg-gradient-to-b from-slate-900 to-slate-950 border border-cyan-500/40 rounded-2xl p-6 shadow-2xl relative overflow-hidden flex flex-col justify-between">
                <div>
                  <div className="text-xs font-bold text-cyan-400 uppercase tracking-wider mb-2">
                    Nova Real-Time Inference
                  </div>

                  {predictionResult ? (
                    <div className="space-y-4 my-4">
                      <div>
                        <span className="text-xs text-slate-400">Target Output ({targetCol}):</span>
                        <div className="text-3xl font-black text-white font-mono mt-1 tracking-tight">
                          {predictionResult.prediction}
                        </div>
                      </div>

                      {predictionResult.confidence_percent && (
                        <div className="space-y-1.5">
                          <div className="flex justify-between text-xs">
                            <span className="text-slate-400">Prediction Confidence:</span>
                            <span className="text-emerald-400 font-mono font-bold">
                              {predictionResult.confidence_percent}%
                            </span>
                          </div>
                          <div className="w-full bg-slate-800 h-2 rounded-full overflow-hidden">
                            <div
                              className="bg-emerald-400 h-full transition-all duration-300"
                              style={{ width: `${predictionResult.confidence_percent}%` }}
                            />
                          </div>
                        </div>
                      )}

                      {predictionResult.probabilities && (
                        <div className="pt-2 border-t border-slate-800 space-y-1.5">
                          <span className="text-[11px] text-slate-400 font-semibold block">
                            Class Probabilities:
                          </span>
                          {Object.entries(predictionResult.probabilities).map(([c, p]) => (
                            <div key={c} className="flex justify-between text-xs font-mono">
                              <span className="text-slate-300">{c}:</span>
                              <span className="text-cyan-300">{p}%</span>
                            </div>
                          ))}
                        </div>
                      )}
                    </div>
                  ) : (
                    <div className="my-8 text-center text-slate-500 text-xs italic">
                      Adjust feature inputs on the left and click "Run Real-Time Prediction" to view output.
                    </div>
                  )}
                </div>

                {/* Model Artifact Actions */}
                <div className="pt-4 border-t border-slate-800 flex items-center justify-between gap-2">
                  <a
                    href={api.getModelDownloadUrl(trainingResults.model_id)}
                    download
                    className="flex-1 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-200 text-xs font-bold flex items-center justify-center gap-1.5 transition-colors"
                  >
                    <Download className="w-3.5 h-3.5" />
                    <span>Download .joblib</span>
                  </a>
                  <button
                    onClick={handleFetchExportCode}
                    className="flex-1 py-2 rounded-xl bg-cyan-500/20 border border-cyan-500/40 hover:bg-cyan-500/30 text-cyan-300 text-xs font-bold flex items-center justify-center gap-1.5 transition-colors"
                  >
                    <Code2 className="w-3.5 h-3.5" />
                    <span>Python Code</span>
                  </button>
                </div>
              </div>

              {/* Batch CSV Testing */}
              <div className="bg-slate-900/70 border border-slate-800/90 rounded-2xl p-5 shadow-xl space-y-3">
                <div className="text-xs font-bold text-white uppercase tracking-wider flex items-center gap-1.5">
                  <FileSpreadsheet className="w-4 h-4 text-purple-400" />
                  <span>Batch CSV Scoring</span>
                </div>
                <p className="text-xs text-slate-400">
                  Upload an unlabeled CSV to batch predict all rows simultaneously.
                </p>

                <input
                  type="file"
                  accept=".csv,.xlsx"
                  onChange={(e) => setBatchFile(e.target.files?.[0] || null)}
                  className="text-xs text-slate-400 file:mr-2 file:py-1.5 file:px-3 file:rounded-lg file:border-0 file:text-xs file:font-semibold file:bg-slate-800 file:text-cyan-300 hover:file:bg-slate-700"
                />

                <button
                  onClick={handleBatchPredict}
                  disabled={!batchFile || isBatchRunning}
                  className="w-full py-2 rounded-xl bg-slate-800 hover:bg-purple-600 disabled:opacity-50 text-white font-bold text-xs flex items-center justify-center gap-2 transition-all cursor-pointer"
                >
                  {isBatchRunning ? (
                    <RefreshCw className="w-3.5 h-3.5 animate-spin" />
                  ) : (
                    <FileSpreadsheet className="w-3.5 h-3.5" />
                  )}
                  <span>Score Batch File</span>
                </button>

                {batchResult && (
                  <div className="p-3 bg-slate-950 rounded-xl border border-slate-800 text-xs space-y-1">
                    <span className="text-emerald-400 font-bold">
                      ✓ Scored {batchResult.total_records_scored} records!
                    </span>
                  </div>
                )}
              </div>
            </div>
          </div>

          {/* Export Code Modal / Box */}
          {exportCode && (
            <div className="bg-slate-950 border border-slate-800 rounded-2xl p-6 shadow-2xl space-y-3">
              <div className="flex items-center justify-between">
                <div className="flex items-center gap-2">
                  <Code2 className="w-4 h-4 text-cyan-400" />
                  <span className="text-sm font-bold text-white">Standalone Python Inference Script</span>
                </div>
                <button
                  onClick={() => {
                    navigator.clipboard.writeText(exportCode);
                    setCopiedCode(true);
                    setTimeout(() => setCopiedCode(false), 2000);
                  }}
                  className="px-3 py-1 rounded-lg bg-slate-800 text-slate-300 hover:text-white text-xs flex items-center gap-1.5"
                >
                  {copiedCode ? <Check className="w-3.5 h-3.5 text-emerald-400" /> : <Copy className="w-3.5 h-3.5" />}
                  <span>{copiedCode ? 'Copied!' : 'Copy Code'}</span>
                </button>
              </div>
              <pre className="bg-slate-900/90 p-4 rounded-xl text-xs font-mono text-cyan-300 overflow-x-auto border border-slate-800">
                {exportCode}
              </pre>
            </div>
          )}
        </div>
      )}
    </div>
  );
};

export default AutoMLStudio;
