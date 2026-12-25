# Nova Analytics 2.0 — Enterprise AutoML & Predictive Intelligence

Nova Analytics is an enterprise-grade automated machine learning (AutoML) platform with a **React + Vite** frontend (featuring interactive 3D particle cosmos visualizations and glassmorphism UI) and a **FastAPI** backend with automated preprocessing, intelligent problem type detection, multi-model benchmark training, diagnostic evaluations, and real-time inference.

---

## ⚡ Complete AutoML Workflow

```text
Upload dataset (CSV / Excel / Benchmark Datasets)
      ↓
Select target column (Interactive distribution inspection)
      ↓
Nova detects problem type (Statistical & heuristic analysis)
      ↓
Regression / Classification Pipeline (Encoding, Scaling, Imputation, Train/Test Split)
      ↓
Train model (Multi-Model AutoML Leaderboard)
      ↓
Accuracy / R² / MAE / RMSE (Confusion Matrix, ROC, Residuals, Actual vs Predicted, Feature Importance)
      ↓
Prediction (Single-record live form, Batch CSV scoring, .joblib download & Python script export)
```

---

## 🚀 Key Features

1. **Dataset Ingestion & Profiling**:
   - Upload custom tabular data (`.csv`, `.xlsx`, `.xls`, `.json`, `.parquet`).
   - 1-Click built-in benchmark datasets:
     - **California Housing Valuation** (Regression)
     - **Telecom Customer Churn** (Binary Classification)
     - **VIP Customer Loyalty Tier** (Multi-Class Classification)
     - **Cardiovascular Health Risk** (Binary Classification)
   - Real-time schema inspection, memory profiling, missing value detection, and statistical distribution summaries.

2. **Intelligent Problem Type Detection**:
   - Automated analysis of the selected target variable ($y$):
     - Continuous numeric variables with high cardinality $\rightarrow$ **Regression**
     - Two distinct classes $\rightarrow$ **Binary Classification**
     - Discrete classes or strings $\rightarrow$ **Multi-Class Classification**
   - Displays detection confidence %, reasoning breakdown, and allows manual overrides.

3. **Multi-Model AutoML Training Engine**:
   - **For Regression**: Random Forest, Gradient Boosting, Ridge Regression, Linear Regression, Decision Tree, Extra Trees, and K-Nearest Neighbors.
   - **For Classification**: Random Forest Classifier, Gradient Boosting Classifier, Logistic Regression, Decision Tree, Extra Trees, Support Vector Machine (SVC), and K-Nearest Neighbors.
   - Select and train all algorithms simultaneously to generate a competitive AutoML Leaderboard and highlight the champion model.

4. **Diagnostics & Visual Metrics**:
   - **Regression**: $R^2$ Score, MAE (Mean Absolute Error), RMSE (Root Mean Squared Error), MSE, MAPE, Actual vs Predicted scatter plot (with ideal $y=x$ line), Residual Distribution histogram, and Feature Importance bar chart.
   - **Classification**: Accuracy %, F1-Score, Precision, Recall, ROC-AUC, interactive Confusion Matrix heatmap, ROC Curve, and Feature Importance ranking.

5. **Live Prediction & Model Export**:
   - **Single-Record Live Form**: Dynamically rendered numeric inputs and dropdown categories with instant confidence estimation.
   - **Batch CSV Scoring**: Upload new test data and download scored predictions.
   - **Standalone Export**: 1-Click download of serialized `.joblib` model bundles and generation of ready-to-run Python inference scripts.

6. **Nova AI Copilot**:
   - Context-aware conversational AI assistant explaining model trade-offs, metrics, and feature weights.

---

## 🛠️ Quick Start Guide

### 1. Start the Platform (One-Click)
Run `start_all.bat` on Windows or start the services individually:

#### Start FastAPI Backend:
```bash
python backend/run.py
```
- API is live on: `http://127.0.0.1:8000`
- Interactive Swagger documentation: `http://127.0.0.1:8000/docs`

#### Start React + Vite Frontend:
```bash
cd frontend
npm run dev
```
- Web Application is live on: `http://localhost:5173`

---

## 📂 Project Structure

```
nova analytics/
├── backend/
│   ├── app/
│   │   ├── main.py                     # FastAPI entrypoint with CORS & routes
│   │   ├── core/
│   │   │   ├── config.py               # Path configurations & directories
│   │   │   └── security.py             # Auth & token management
│   │   ├── api/
│   │   │   ├── auth.py                 # Authentication endpoints
│   │   │   ├── datasets.py             # Dataset upload, preview & profiling
│   │   │   ├── automl.py               # Detection, training & leaderboard
│   │   │   ├── predict.py              # Single & batch inference, export
│   │   │   └── ai_assistant.py         # AI explainability chat
│   │   ├── ml/
│   │   │   ├── detector.py             # Problem type detection engine
│   │   │   ├── preprocessor.py         # Scaling, encoding & imputer pipeline
│   │   │   ├── trainer.py              # AutoML multi-model training suite
│   │   │   ├── evaluator.py            # Metrics, confusion matrix & residuals
│   │   │   └── pipeline.py             # Inference pipeline & joblib loader
│   │   └── storage/
│   │       ├── uploads/                # User uploaded datasets
│   │       ├── models/                 # Saved .joblib model artifacts
│   │       └── sample_data/            # Built-in benchmark datasets
│   ├── run.py                          # Backend server runner
│   └── test_ml_engine.py               # Automated ML pipeline test suite
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── ThreeBackground.jsx      # 3D interactive particle cosmos
│   │   │   ├── StepWizard.jsx           # 6-Step workflow navigation
│   │   │   ├── MetricCard.jsx           # Metric KPI card component
│   │   │   └── Charts/
│   │   │       ├── ConfusionMatrixChart.jsx
│   │   │       ├── RocCurveChart.jsx
│   │   │       ├── ActualVsPredictedChart.jsx
│   │   │       ├── ResidualsChart.jsx
│   │   │       └── FeatureImportanceChart.jsx
│   │   ├── pages/
│   │   │   ├── AutoMLStudio.jsx         # Primary 6-step AutoML Studio
│   │   │   ├── DatasetsPage.jsx         # Dataset exploration & profiling
│   │   │   ├── ModelsPage.jsx           # Leaderboard & model registry
│   │   │   ├── PredictPage.jsx          # Live prediction center
│   │   │   ├── AIAssistantPage.jsx      # Nova AI Data Science copilot
│   │   │   └── LoginPage.jsx            # Authentication page
│   │   ├── services/
│   │   │   └── api.js                   # Axios client for FastAPI backend
│   │   ├── context/
│   │   │   ├── AuthContext.jsx
│   │   │   └── AutoMLContext.jsx
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
├── start_all.bat                        # One-click launcher script
└── README.md
```
