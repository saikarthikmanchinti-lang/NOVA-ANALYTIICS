import React, { useState, useEffect } from 'react';
import {
  FileText,
  Download,
  CheckCircle2,
  ExternalLink,
  BookOpen,
  User,
  GraduationCap,
  Layers,
  Sparkles,
  ShieldCheck,
  Calendar,
  Eye,
} from 'lucide-react';
import api from '../services/api';

const REPORT_SECTIONS = [
  { page: '1', title: 'Title & Declaration', desc: 'B.Tech academic submission details and project metadata' },
  { page: '2', title: 'Table of Contents', desc: 'Complete breakdown of all chapters and sub-sections' },
  { page: '3', title: 'Abstract', desc: 'Executive overview, motivation, and system objectives' },
  { page: '4', title: '1. Introduction', desc: 'Background in Automated Machine Learning & industry challenges' },
  { page: '5', title: '2. Problem Statement', desc: 'Addressing manual pipeline friction, model selection, and deployment latency' },
  { page: '6', title: '3. Objectives', desc: 'End-to-end automated classification, regression, diagnostics & inference' },
  { page: '7', title: '4. System Architecture', desc: 'Decoupled FastAPI backend, React+Vite UI, and Scikit-Learn core' },
  { page: '8', title: '5. Methodology & Workflow', desc: 'Automated 6-step lifecycle from ingestion to production' },
  { page: '9', title: '6. Dataset Ingestion & Profiling', desc: 'Schema validation, missing value imputation, type inference' },
  { page: '10', title: '7. Problem Detection Engine', desc: 'Dynamic heuristics for binary, multiclass, and regression tasks' },
  { page: '11', title: '8. Automated Feature Engineering', desc: 'StandardScaler, OneHotEncoder, and iterative preprocessing' },
  { page: '12', title: '9. Machine Learning Model Suite', desc: 'Random Forest, Gradient Boosting, Ridge, Logistic Regression' },
  { page: '13', title: '10. Champion Selection & Leaderboard', desc: 'Multi-metric benchmark (Accuracy, F1, R², MAE, RMSE)' },
  { page: '14', title: '11. Model Diagnostics & Visualizations', desc: 'Confusion matrices, feature importance, residual analysis' },
  { page: '15', title: '12. Real-Time Inference & Deployment', desc: 'Single-sample form prediction & batch CSV inference' },
  { page: '16', title: '13. Nova AI Copilot Integration', desc: 'LLM-assisted dataset interpretation & contextual insights' },
  { page: '17', title: '14. Experimental Results & Analysis', desc: 'Empirical evaluation on Housing, Titanic & Iris benchmarks' },
  { page: '18', title: '15. Testing & System Verification', desc: 'Unit, integration, latency, and end-to-end proxy tests' },
  { page: '19', title: '16. Conclusion & Future Enhancements', desc: 'Summary of contributions, SHAP explainability, GPU acceleration' },
  { page: '20', title: '17. References', desc: 'Academic literature, Scikit-Learn, FastAPI, and Vite references' },
];

const ReportsPage = () => {
  const [reportInfo, setReportInfo] = useState(null);
  const [loading, setLoading] = useState(true);
  const [previewTab, setPreviewTab] = useState('overview'); // 'overview' | 'pdf'

  useEffect(() => {
    const fetchInfo = async () => {
      try {
        const res = await api.getReportInfo();
        setReportInfo(res.data);
      } catch (err) {
        console.error('Failed to load report info', err);
      } finally {
        setLoading(false);
      }
    };
    fetchInfo();
  }, []);

  const downloadUrl = api.getReportDownloadUrl();

  return (
    <div className="space-y-6 max-w-7xl mx-auto pb-12">
      {/* Header Banner */}
      <div className="relative rounded-3xl bg-gradient-to-r from-slate-900 via-indigo-950/60 to-slate-900 border border-slate-800/80 p-6 md:p-8 overflow-hidden shadow-2xl">
        <div className="absolute top-0 right-0 -mr-16 -mt-16 w-64 h-64 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none" />
        <div className="absolute bottom-0 left-1/3 -mb-16 w-64 h-64 bg-purple-500/10 rounded-full blur-3xl pointer-events-none" />

        <div className="relative z-10 flex flex-col md:flex-row md:items-center justify-between gap-6">
          <div className="space-y-2">
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-cyan-500/10 border border-cyan-500/30 text-cyan-300 text-xs font-semibold">
              <GraduationCap className="w-4 h-4" />
              <span>Official Academic Project Report</span>
            </div>
            <h1 className="text-2xl md:text-3xl font-black tracking-tight text-white">
              Nova Analytics 2.0 Project Report
            </h1>
            <p className="text-slate-400 text-sm max-w-2xl">
              Complete 20-Page B.Tech Final Project Report formatted to academic standards (A4, 1.5 spacing, 12pt Times New Roman, centered pagination).
            </p>
          </div>

          <div className="flex flex-wrap items-center gap-3">
            <a
              href={downloadUrl}
              download="Nova_Analytics_2.0_AI_ML_Project_Report.pdf"
              className="flex items-center gap-2 px-5 py-3 rounded-xl bg-gradient-to-r from-cyan-500 to-blue-600 hover:from-cyan-400 hover:to-blue-500 text-white font-bold text-sm shadow-lg shadow-cyan-500/25 transition-all transform hover:-translate-y-0.5 active:translate-y-0"
            >
              <Download className="w-4 h-4" />
              <span>Download PDF (20 Pages)</span>
            </a>
            <a
              href={downloadUrl}
              target="_blank"
              rel="noopener noreferrer"
              className="flex items-center gap-2 px-4 py-3 rounded-xl bg-slate-800/80 hover:bg-slate-700/80 border border-slate-700 text-slate-200 font-semibold text-sm transition-all"
            >
              <ExternalLink className="w-4 h-4" />
              <span>Open in New Tab</span>
            </a>
          </div>
        </div>
      </div>

      {/* Metadata Cards Grid */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        {/* Student Name */}
        <div className="bg-slate-900/60 backdrop-blur-md border border-slate-800/80 rounded-2xl p-4 flex items-center gap-4">
          <div className="w-12 h-12 rounded-xl bg-cyan-500/10 border border-cyan-500/30 flex items-center justify-center text-cyan-400 shrink-0">
            <User className="w-6 h-6" />
          </div>
          <div className="min-w-0">
            <div className="text-[11px] font-bold text-slate-400 uppercase tracking-wider">Candidate</div>
            <div className="text-sm font-black text-white truncate">
              {reportInfo?.student_name || 'MANCHINTI SAI KARTHIK REDDY'}
            </div>
            <div className="text-[11px] font-mono text-cyan-300">
              {reportInfo?.roll_number || 'NC.AI.U4AID25062'}
            </div>
          </div>
        </div>

        {/* Academic Program */}
        <div className="bg-slate-900/60 backdrop-blur-md border border-slate-800/80 rounded-2xl p-4 flex items-center gap-4">
          <div className="w-12 h-12 rounded-xl bg-purple-500/10 border border-purple-500/30 flex items-center justify-center text-purple-400 shrink-0">
            <GraduationCap className="w-6 h-6" />
          </div>
          <div className="min-w-0">
            <div className="text-[11px] font-bold text-slate-400 uppercase tracking-wider">Degree</div>
            <div className="text-sm font-bold text-slate-100 truncate">B.Tech in AI & ML</div>
            <div className="text-[11px] text-purple-300">Academic Year 2025–2026</div>
          </div>
        </div>

        {/* Document Format */}
        <div className="bg-slate-900/60 backdrop-blur-md border border-slate-800/80 rounded-2xl p-4 flex items-center gap-4">
          <div className="w-12 h-12 rounded-xl bg-blue-500/10 border border-blue-500/30 flex items-center justify-center text-blue-400 shrink-0">
            <FileText className="w-6 h-6" />
          </div>
          <div className="min-w-0">
            <div className="text-[11px] font-bold text-slate-400 uppercase tracking-wider">Document Length</div>
            <div className="text-sm font-black text-white">20 Pages Formatted</div>
            <div className="text-[11px] text-blue-300">A4 • 1.5 Spacing • Times New Roman</div>
          </div>
        </div>

        {/* Verification Status */}
        <div className="bg-slate-900/60 backdrop-blur-md border border-slate-800/80 rounded-2xl p-4 flex items-center gap-4">
          <div className="w-12 h-12 rounded-xl bg-emerald-500/10 border border-emerald-500/30 flex items-center justify-center text-emerald-400 shrink-0">
            <ShieldCheck className="w-6 h-6" />
          </div>
          <div className="min-w-0">
            <div className="text-[11px] font-bold text-slate-400 uppercase tracking-wider">Verification</div>
            <div className="text-sm font-bold text-emerald-400 flex items-center gap-1">
              <CheckCircle2 className="w-4 h-4" /> Ready for Defense
            </div>
            <div className="text-[11px] text-slate-400">PDF Ready on Localhost</div>
          </div>
        </div>
      </div>

      {/* Tabs Switcher */}
      <div className="flex items-center gap-2 border-b border-slate-800/80 pb-2">
        <button
          onClick={() => setPreviewTab('overview')}
          className={`flex items-center gap-2 px-4 py-2 rounded-xl font-semibold text-sm transition-all ${
            previewTab === 'overview'
              ? 'bg-cyan-500/20 text-cyan-300 border border-cyan-500/40 shadow-sm'
              : 'text-slate-400 hover:text-slate-200'
          }`}
        >
          <BookOpen className="w-4 h-4" />
          <span>Chapter Index & TOC</span>
        </button>

        <button
          onClick={() => setPreviewTab('pdf')}
          className={`flex items-center gap-2 px-4 py-2 rounded-xl font-semibold text-sm transition-all ${
            previewTab === 'pdf'
              ? 'bg-cyan-500/20 text-cyan-300 border border-cyan-500/40 shadow-sm'
              : 'text-slate-400 hover:text-slate-200'
          }`}
        >
          <Eye className="w-4 h-4" />
          <span>Inline PDF Viewer</span>
        </button>
      </div>

      {/* Content View */}
      {previewTab === 'overview' ? (
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Chapter Breakdown List (2 Cols) */}
          <div className="lg:col-span-2 space-y-3">
            <h3 className="text-base font-bold text-white flex items-center gap-2">
              <BookOpen className="w-4 h-4 text-cyan-400" />
              <span>Table of Contents (20 Pages)</span>
            </h3>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
              {REPORT_SECTIONS.map((sec, idx) => (
                <div
                  key={idx}
                  className="bg-slate-900/70 border border-slate-800/80 hover:border-cyan-500/40 rounded-2xl p-3.5 transition-all group"
                >
                  <div className="flex items-center justify-between mb-1.5">
                    <span className="text-xs font-bold text-white group-hover:text-cyan-300 transition-colors truncate">
                      {sec.title}
                    </span>
                    <span className="text-[10px] font-mono px-2 py-0.5 rounded bg-slate-800 text-cyan-400 border border-slate-700">
                      Page {sec.page}
                    </span>
                  </div>
                  <p className="text-[11px] text-slate-400 line-clamp-2 leading-relaxed">{sec.desc}</p>
                </div>
              ))}
            </div>
          </div>

          {/* Project Highlights Sidebar */}
          <div className="space-y-4">
            <div className="bg-slate-900/80 border border-slate-800/90 rounded-2xl p-5 space-y-4">
              <h3 className="text-sm font-bold text-white uppercase tracking-wider flex items-center gap-2">
                <Sparkles className="w-4 h-4 text-purple-400" />
                <span>Executive Summary</span>
              </h3>

              <p className="text-xs text-slate-300 leading-relaxed">
                Nova Analytics 2.0 represents a modern AI-powered automated machine learning platform designed to streamline end-to-end data analytics and predictive modeling.
              </p>

              <div className="space-y-2 pt-2 border-t border-slate-800 text-xs">
                <div className="flex items-center justify-between text-slate-400">
                  <span>Target Page Count:</span>
                  <span className="font-semibold text-white">20 Pages</span>
                </div>
                <div className="flex items-center justify-between text-slate-400">
                  <span>Backend Engine:</span>
                  <span className="font-semibold text-white">FastAPI 2.0 (Port 8000 Internal)</span>
                </div>
                <div className="flex items-center justify-between text-slate-400">
                  <span>Frontend Architecture:</span>
                  <span className="font-semibold text-white">React + Vite (Port 5173)</span>
                </div>
                <div className="flex items-center justify-between text-slate-400">
                  <span>Routing:</span>
                  <span className="font-semibold text-cyan-400">Unified /api Proxy</span>
                </div>
                <div className="flex items-center justify-between text-slate-400">
                  <span>Algorithms Supported:</span>
                  <span className="font-semibold text-purple-300">Classification & Regression</span>
                </div>
              </div>

              <div className="pt-3">
                <a
                  href={downloadUrl}
                  download="Nova_Analytics_2.0_AI_ML_Project_Report.pdf"
                  className="w-full flex items-center justify-center gap-2 px-4 py-2.5 rounded-xl bg-cyan-500/20 hover:bg-cyan-500/30 border border-cyan-500/50 text-cyan-300 font-bold text-xs transition-all"
                >
                  <Download className="w-4 h-4" />
                  <span>Download Complete PDF</span>
                </a>
              </div>
            </div>
          </div>
        </div>
      ) : (
        /* PDF Preview Iframe */
        <div className="w-full h-[800px] rounded-2xl overflow-hidden border border-slate-800 bg-slate-900 shadow-2xl">
          <iframe
            src={`${downloadUrl}#toolbar=1`}
            title="Nova Analytics 2.0 Project Report Preview"
            className="w-full h-full border-0"
          />
        </div>
      )}
    </div>
  );
};

export default ReportsPage;
