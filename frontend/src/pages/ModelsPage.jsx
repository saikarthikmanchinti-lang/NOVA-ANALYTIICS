import React, { useState, useEffect } from 'react';
import { Trophy, Award, Download, ArrowRight, Play, RefreshCw, Cpu, Layers } from 'lucide-react';
import api from '../services/api';
import { useAutoML } from '../context/AutoMLContext';

const ModelsPage = ({ setActivePage }) => {
  const [models, setModels] = useState([]);
  const [loading, setLoading] = useState(true);
  const { setCurrentStep } = useAutoML();

  const fetchModels = async () => {
    setLoading(true);
    try {
      const res = await api.getModels();
      setModels(res.data.models || []);
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchModels();
  }, []);

  return (
    <div className="w-full max-w-7xl mx-auto space-y-6">
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <h2 className="text-2xl font-black tracking-tight text-white flex items-center gap-2.5">
            <Trophy className="w-6 h-6 text-amber-400" />
            Model Registry & Leaderboards
          </h2>
          <p className="text-sm text-slate-400">
            Historical record of trained AutoML models, performance benchmarks, and serialized inference pipelines.
          </p>
        </div>

        <button
          onClick={fetchModels}
          className="px-3.5 py-1.5 rounded-xl bg-slate-800 text-slate-300 hover:text-white text-xs font-semibold flex items-center gap-1.5 self-start"
        >
          <RefreshCw className={`w-3.5 h-3.5 ${loading ? 'animate-spin' : ''}`} />
          <span>Refresh Models</span>
        </button>
      </div>

      {models.length > 0 ? (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
          {models.map((m) => (
            <div
              key={m.model_id}
              className="bg-slate-900/70 border border-slate-800/90 hover:border-cyan-500/50 rounded-2xl p-5 shadow-xl flex flex-col justify-between group transition-all duration-300"
            >
              <div>
                <div className="flex items-center justify-between mb-3">
                  <span className="text-[10px] font-mono px-2 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/30 font-semibold">
                    {m.problem_type}
                  </span>
                  <span className="text-[10px] text-slate-500 font-mono">{m.created_at}</span>
                </div>

                <div className="flex items-center gap-2 mb-1">
                  <Award className="w-4 h-4 text-amber-400" />
                  <h3 className="text-base font-bold text-white group-hover:text-cyan-300 transition-colors">
                    {m.champion_name}
                  </h3>
                </div>

                <div className="text-xs text-slate-400 mb-4 space-y-1">
                  <div>Target: <span className="font-mono text-slate-200">{m.target_col}</span></div>
                  <div>Dataset: <span className="font-mono text-slate-200">{m.dataset_name}</span></div>
                </div>

                <div className="p-3 bg-slate-950/80 rounded-xl border border-slate-800/80 flex items-center justify-between mb-4">
                  <span className="text-xs text-slate-400">{m.primary_metric_name}</span>
                  <span className="text-lg font-mono font-bold text-cyan-400">
                    {m.primary_metric_value}
                  </span>
                </div>
              </div>

              <div className="flex items-center gap-2 pt-2 border-t border-slate-800/60">
                <a
                  href={api.getModelDownloadUrl(m.model_id)}
                  download
                  className="flex-1 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-300 text-xs font-bold flex items-center justify-center gap-1.5 transition-colors"
                >
                  <Download className="w-3.5 h-3.5" />
                  <span>.joblib</span>
                </a>
                <button
                  onClick={() => {
                    setActivePage('predict');
                  }}
                  className="flex-1 py-2 rounded-xl bg-cyan-500/20 hover:bg-cyan-500/30 border border-cyan-500/40 text-cyan-300 text-xs font-bold flex items-center justify-center gap-1.5 transition-colors"
                >
                  <Cpu className="w-3.5 h-3.5" />
                  <span>Predict</span>
                </button>
              </div>
            </div>
          ))}
        </div>
      ) : (
        <div className="text-center py-16 bg-slate-900/40 border border-slate-800 rounded-3xl p-8 space-y-4">
          <Trophy className="w-12 h-12 text-slate-600 mx-auto" />
          <h3 className="text-lg font-bold text-white">No Trained Models Found Yet</h3>
          <p className="text-xs text-slate-400 max-w-md mx-auto">
            Launch the AutoML pipeline from the studio to train multiple candidate algorithms and save your first champion model!
          </p>
          <button
            onClick={() => setActivePage('automl')}
            className="px-5 py-2.5 rounded-xl bg-gradient-to-r from-cyan-500 to-blue-600 text-slate-950 font-bold text-xs inline-flex items-center gap-2 shadow-lg shadow-cyan-500/20"
          >
            <span>Go to AutoML Studio</span>
            <ArrowRight className="w-4 h-4" />
          </button>
        </div>
      )}
    </div>
  );
};

export default ModelsPage;
