import React, { useState, useEffect } from 'react';
import { Database, Upload, Eye, BarChart3, AlertCircle, ArrowRight, Table, Layers } from 'lucide-react';
import { useAutoML } from '../context/AutoMLContext';
import api from '../services/api';
import MetricCard from '../components/MetricCard';

const DatasetsPage = ({ setActivePage }) => {
  const { dataset, handleDatasetLoaded } = useAutoML();
  const [samples, setSamples] = useState([]);
  const [loading, setLoading] = useState(false);
  const [previewRows, setPreviewRows] = useState([]);
  const [activeTab, setActiveTab] = useState('columns'); // 'columns' or 'preview'

  useEffect(() => {
    const loadSamples = async () => {
      try {
        const res = await api.getSampleDatasets();
        setSamples(res.data.samples || []);
      } catch (e) {
        console.error(e);
      }
    };
    loadSamples();
  }, []);

  useEffect(() => {
    if (dataset?.dataset_id) {
      api.getDatasetPreview(dataset.dataset_id, 30)
        .then((res) => setPreviewRows(res.data.rows || []))
        .catch(console.error);
    }
  }, [dataset]);

  const handleSelectSample = async (id) => {
    setLoading(true);
    try {
      const res = await api.loadSampleDataset(id);
      handleDatasetLoaded(res.data);
    } catch (e) {
      alert('Failed to load sample dataset.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="w-full max-w-7xl mx-auto space-y-6">
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <h2 className="text-2xl font-black tracking-tight text-white flex items-center gap-2.5">
            <Database className="w-6 h-6 text-cyan-400" />
            Dataset Center & Explorer
          </h2>
          <p className="text-sm text-slate-400">
            Inspect dataset schemas, missing values, column statistical profiles, and tabular data records.
          </p>
        </div>

        {dataset && (
          <button
            onClick={() => setActivePage('automl')}
            className="px-4 py-2 rounded-xl bg-gradient-to-r from-cyan-500 to-blue-600 hover:from-cyan-400 hover:to-blue-500 text-slate-950 font-bold text-xs flex items-center gap-2 shadow-lg shadow-cyan-500/20"
          >
            <span>Launch AutoML on this Dataset</span>
            <ArrowRight className="w-4 h-4" />
          </button>
        )}
      </div>

      {dataset ? (
        <div className="space-y-6">
          {/* Metrics */}
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
            <MetricCard title="Total Rows" value={dataset.total_rows} subtitle="Data instances" icon={Database} />
            <MetricCard title="Total Columns" value={dataset.total_cols} subtitle="Feature attributes" icon={Layers} color="purple" />
            <MetricCard
              title="Missing Ratio"
              value={`${dataset.missing_percentage}%`}
              subtitle={`${dataset.missing_cells} cells empty`}
              icon={AlertCircle}
              color={dataset.missing_percentage > 5 ? 'rose' : 'emerald'}
            />
            <MetricCard
              title="Memory Footprint"
              value={`${dataset.memory_usage_kb} KB`}
              subtitle="Data structure"
              icon={BarChart3}
              color="blue"
            />
          </div>

          {/* Tab Navigation */}
          <div className="flex items-center gap-3 border-b border-slate-800 pb-2">
            <button
              onClick={() => setActiveTab('columns')}
              className={`px-4 py-2 rounded-xl text-xs font-bold transition-all ${
                activeTab === 'columns'
                  ? 'bg-cyan-500/20 text-cyan-300 border border-cyan-500/40'
                  : 'text-slate-400 hover:text-slate-200'
              }`}
            >
              Column Schema & Statistics ({dataset.columns.length})
            </button>
            <button
              onClick={() => setActiveTab('preview')}
              className={`px-4 py-2 rounded-xl text-xs font-bold transition-all ${
                activeTab === 'preview'
                  ? 'bg-cyan-500/20 text-cyan-300 border border-cyan-500/40'
                  : 'text-slate-400 hover:text-slate-200'
              }`}
            >
              Tabular Data Records ({previewRows.length} Rows)
            </button>
          </div>

          {/* Columns View */}
          {activeTab === 'columns' && (
            <div className="bg-slate-900/70 border border-slate-800/90 rounded-2xl overflow-hidden shadow-xl">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="bg-slate-950/80 border-b border-slate-800 text-slate-400 font-semibold uppercase tracking-wider">
                    <th className="py-3 px-4">Column Name</th>
                    <th className="py-3 px-4">Data Type</th>
                    <th className="py-3 px-4">Missing %</th>
                    <th className="py-3 px-4">Unique Cardinality</th>
                    <th className="py-3 px-4">Summary Stats / Top Value</th>
                    <th className="py-3 px-4">Sample Values</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono">
                  {dataset.columns.map((c) => (
                    <tr key={c.name} className="hover:bg-slate-800/30 transition-colors">
                      <td className="py-3 px-4 text-white font-bold">{c.name}</td>
                      <td className="py-3 px-4">
                        <span
                          className={`text-[10px] px-2 py-0.5 rounded font-semibold ${
                            c.is_numeric
                              ? 'bg-blue-500/20 text-blue-300 border border-blue-500/30'
                              : 'bg-purple-500/20 text-purple-300 border border-purple-500/30'
                          }`}
                        >
                          {c.dtype}
                        </span>
                      </td>
                      <td className="py-3 px-4 text-slate-300">{c.missing_percent}%</td>
                      <td className="py-3 px-4 text-cyan-400">{c.unique_count}</td>
                      <td className="py-3 px-4 text-slate-300">
                        {c.is_numeric
                          ? `Mean: ${c.mean} | Min: ${c.min} | Max: ${c.max}`
                          : `Top: ${c.top_category || '—'}`}
                      </td>
                      <td className="py-3 px-4 text-slate-400 truncate max-w-[200px]">
                        {c.sample_values?.slice(0, 3).join(', ')}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}

          {/* Tabular Preview */}
          {activeTab === 'preview' && (
            <div className="bg-slate-900/70 border border-slate-800/90 rounded-2xl overflow-x-auto shadow-xl">
              <table className="w-full text-left text-xs">
                <thead>
                  <tr className="bg-slate-950/80 border-b border-slate-800 text-slate-400 font-semibold uppercase tracking-wider">
                    {dataset.column_names.map((col) => (
                      <th key={col} className="py-3 px-4 whitespace-nowrap font-mono text-cyan-400">
                        {col}
                      </th>
                    ))}
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800/60 font-mono text-slate-300">
                  {previewRows.map((row, idx) => (
                    <tr key={idx} className="hover:bg-slate-800/40 transition-colors">
                      {dataset.column_names.map((col) => (
                        <td key={col} className="py-2.5 px-4 whitespace-nowrap">
                          {row[col] !== null && row[col] !== undefined ? String(row[col]) : '—'}
                        </td>
                      ))}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>
      ) : (
        <div className="text-center py-16 bg-slate-900/40 border border-slate-800 rounded-3xl p-8 space-y-4">
          <Database className="w-12 h-12 text-slate-600 mx-auto" />
          <h3 className="text-lg font-bold text-white">No Active Dataset Loaded</h3>
          <p className="text-xs text-slate-400 max-w-md mx-auto">
            Choose a benchmark sample dataset below or head to the AutoML Studio to upload your own custom tabular dataset.
          </p>
          <div className="flex flex-wrap justify-center gap-3 pt-2">
            {samples.map((s) => (
              <button
                key={s.id}
                onClick={() => handleSelectSample(s.id)}
                className="px-4 py-2 rounded-xl bg-slate-800 hover:bg-cyan-500 hover:text-slate-950 text-slate-200 text-xs font-bold transition-all"
              >
                Load {s.name}
              </button>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};

export default DatasetsPage;
