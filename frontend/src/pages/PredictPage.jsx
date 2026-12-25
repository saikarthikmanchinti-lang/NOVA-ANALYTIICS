import React, { useState, useEffect } from 'react';
import { Cpu, Sparkles, RefreshCw, Layers, FileSpreadsheet, Download, CheckCircle2 } from 'lucide-react';
import api from '../services/api';
import { useAutoML } from '../context/AutoMLContext';

const PredictPage = ({ setActivePage }) => {
  const { trainingResults, championModel } = useAutoML();
  const [models, setModels] = useState([]);
  const [selectedModelId, setSelectedModelId] = useState(trainingResults?.model_id || '');
  const [modelDetails, setModelDetails] = useState(null);
  const [inputVals, setInputVals] = useState({});
  const [prediction, setPrediction] = useState(null);
  const [isPredicting, setIsPredicting] = useState(false);

  useEffect(() => {
    api.getModels().then((res) => {
      const list = res.data.models || [];
      setModels(list);
      if (!selectedModelId && list.length > 0) {
        setSelectedModelId(list[0].model_id);
      }
    }).catch(console.error);
  }, []);

  useEffect(() => {
    if (selectedModelId) {
      api.getModelDetails(selectedModelId).then((res) => {
        setModelDetails(res.data);
        const meta = res.data.feature_metadata || {};
        const initial = {};
        Object.keys(meta).forEach((k) => {
          if (meta[k].type === 'numeric') {
            initial[k] = meta[k].median ?? meta[k].mean ?? 0;
          } else {
            initial[k] = meta[k].categories?.[0] || 'Unknown';
          }
        });
        setInputVals(initial);
        setPrediction(null);
      }).catch(console.error);
    }
  }, [selectedModelId]);

  const handlePredict = async () => {
    if (!selectedModelId) return;
    setIsPredicting(true);
    try {
      const res = await api.predictSingle(selectedModelId, inputVals);
      setPrediction(res.data);
    } catch (e) {
      alert('Prediction failed: ' + (e.response?.data?.detail || e.message));
    } finally {
      setIsPredicting(false);
    }
  };

  return (
    <div className="w-full max-w-7xl mx-auto space-y-6">
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <h2 className="text-2xl font-black tracking-tight text-white flex items-center gap-2.5">
            <Cpu className="w-6 h-6 text-cyan-400" />
            Live Prediction & Inference Console
          </h2>
          <p className="text-sm text-slate-400">
            Interactive real-time inference engine and batch testing across all deployed models.
          </p>
        </div>

        {/* Model Selector Dropdown */}
        {models.length > 0 && (
          <div className="flex items-center gap-2 bg-slate-900 border border-slate-800 rounded-xl px-3 py-1.5 self-start">
            <span className="text-xs text-slate-400 font-semibold">Model:</span>
            <select
              value={selectedModelId}
              onChange={(e) => setSelectedModelId(e.target.value)}
              className="bg-transparent text-xs font-bold text-cyan-300 focus:outline-none"
            >
              {models.map((m) => (
                <option key={m.model_id} value={m.model_id} className="bg-slate-900 text-white">
                  {m.champion_name} ({m.dataset_name})
                </option>
              ))}
            </select>
          </div>
        )}
      </div>

      {modelDetails ? (
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Inputs */}
          <div className="bg-slate-900/70 border border-slate-800/90 rounded-2xl p-6 shadow-xl lg:col-span-2 space-y-4">
            <div className="flex items-center justify-between border-b border-slate-800 pb-3">
              <div>
                <h3 className="text-sm font-bold text-white uppercase tracking-wider">
                  Feature Parameters
                </h3>
                <p className="text-xs text-slate-400">
                  Target: <span className="font-mono text-cyan-300 font-bold">{modelDetails.target_col}</span> | Type:{' '}
                  <span className="text-purple-300 font-semibold">{modelDetails.problem_type}</span>
                </p>
              </div>
              <span className="text-xs font-mono text-slate-400">
                {Object.keys(inputVals).length} Inputs
              </span>
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
              {modelDetails.feature_metadata &&
                Object.entries(modelDetails.feature_metadata).map(([f, meta]) => {
                  if (meta.type === 'numeric') {
                    return (
                      <div key={f} className="space-y-1">
                        <div className="flex justify-between text-xs">
                          <label className="font-mono text-slate-300 font-semibold">{f}</label>
                          <span className="text-cyan-400 font-mono text-[11px]">
                            Default: {meta.median}
                          </span>
                        </div>
                        <input
                          type="number"
                          value={inputVals[f] ?? meta.median}
                          onChange={(e) =>
                            setInputVals({ ...inputVals, [f]: parseFloat(e.target.value) || 0 })
                          }
                          className="w-full bg-slate-950 border border-slate-800 focus:border-cyan-500 rounded-xl px-3 py-2 text-sm text-white font-mono focus:outline-none"
                        />
                      </div>
                    );
                  } else {
                    return (
                      <div key={f} className="space-y-1">
                        <label className="font-mono text-xs text-slate-300 font-semibold block">{f}</label>
                        <select
                          value={inputVals[f] ?? meta.categories?.[0]}
                          onChange={(e) => setInputVals({ ...inputVals, [f]: e.target.value })}
                          className="w-full bg-slate-950 border border-slate-800 focus:border-cyan-500 rounded-xl px-3 py-2 text-sm text-white focus:outline-none"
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
                })}
            </div>

            <button
              onClick={handlePredict}
              disabled={isPredicting}
              className="w-full mt-4 py-3.5 rounded-xl bg-gradient-to-r from-cyan-500 to-blue-600 hover:from-cyan-400 hover:to-blue-500 text-slate-950 font-bold text-sm flex items-center justify-center gap-2 shadow-xl shadow-cyan-500/20 transition-all cursor-pointer"
            >
              {isPredicting ? (
                <>
                  <RefreshCw className="w-4 h-4 animate-spin" />
                  <span>Calculating Prediction...</span>
                </>
              ) : (
                <>
                  <Sparkles className="w-4 h-4" />
                  <span>Execute Prediction</span>
                </>
              )}
            </button>
          </div>

          {/* Result Output */}
          <div className="space-y-6">
            <div className="bg-gradient-to-b from-slate-900 to-slate-950 border border-cyan-500/40 rounded-2xl p-6 shadow-2xl space-y-4">
              <div className="text-xs font-bold text-cyan-400 uppercase tracking-wider">
                Predicted Inference Output
              </div>

              {prediction ? (
                <div className="space-y-4">
                  <div>
                    <span className="text-xs text-slate-400">Target Value ({modelDetails.target_col}):</span>
                    <div className="text-3xl font-black text-white font-mono mt-1">
                      {prediction.prediction}
                    </div>
                  </div>

                  {prediction.confidence_percent && (
                    <div className="space-y-1">
                      <div className="flex justify-between text-xs">
                        <span className="text-slate-400">Confidence:</span>
                        <span className="text-emerald-400 font-mono font-bold">
                          {prediction.confidence_percent}%
                        </span>
                      </div>
                      <div className="w-full bg-slate-800 h-2 rounded-full overflow-hidden">
                        <div
                          className="bg-emerald-400 h-full"
                          style={{ width: `${prediction.confidence_percent}%` }}
                        />
                      </div>
                    </div>
                  )}

                  {prediction.probabilities && (
                    <div className="pt-2 border-t border-slate-800 space-y-1.5">
                      <span className="text-[11px] text-slate-400 font-semibold block">
                        Class Probabilities:
                      </span>
                      {Object.entries(prediction.probabilities).map(([c, p]) => (
                        <div key={c} className="flex justify-between text-xs font-mono">
                          <span className="text-slate-300">{c}:</span>
                          <span className="text-cyan-300">{p}%</span>
                        </div>
                      ))}
                    </div>
                  )}
                </div>
              ) : (
                <div className="py-12 text-center text-slate-500 text-xs italic">
                  Provide input feature parameters and click "Execute Prediction" to see output.
                </div>
              )}

              <div className="pt-4 border-t border-slate-800">
                <a
                  href={api.getModelDownloadUrl(selectedModelId)}
                  download
                  className="w-full py-2.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-200 text-xs font-bold flex items-center justify-center gap-2 transition-colors"
                >
                  <Download className="w-4 h-4" />
                  <span>Download Trained Pipeline (.joblib)</span>
                </a>
              </div>
            </div>
          </div>
        </div>
      ) : (
        <div className="text-center py-16 bg-slate-900/40 border border-slate-800 rounded-3xl p-8 space-y-4">
          <Cpu className="w-12 h-12 text-slate-600 mx-auto" />
          <h3 className="text-lg font-bold text-white">No Models Available for Prediction</h3>
          <p className="text-xs text-slate-400 max-w-md mx-auto">
            Please run the AutoML training workflow first to generate a trained model artifact.
          </p>
          <button
            onClick={() => setActivePage('automl')}
            className="px-5 py-2.5 rounded-xl bg-gradient-to-r from-cyan-500 to-blue-600 text-slate-950 font-bold text-xs"
          >
            Launch AutoML Studio
          </button>
        </div>
      )}
    </div>
  );
};

export default PredictPage;
