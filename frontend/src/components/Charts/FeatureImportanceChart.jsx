import React from 'react';

const FeatureImportanceChart = ({ featureImportance }) => {
  if (!featureImportance || featureImportance.length === 0) {
    return <div className="text-sm text-slate-500 italic p-4">No feature importance weights available.</div>;
  }

  const maxImportance = Math.max(...featureImportance.map((f) => f.importance), 0.0001);

  return (
    <div className="w-full flex flex-col space-y-2.5">
      <div className="flex items-center justify-between text-xs font-semibold uppercase tracking-wider text-slate-400 mb-1">
        <span>Predictive Feature</span>
        <span>Relative Weight / Impact</span>
      </div>

      {featureImportance.slice(0, 8).map((feat, idx) => {
        const widthPct = Math.round((feat.importance / maxImportance) * 100);

        return (
          <div key={idx} className="flex flex-col space-y-1 group">
            <div className="flex items-center justify-between text-xs">
              <span className="font-mono text-slate-300 font-medium group-hover:text-cyan-300 transition-colors">
                {feat.feature}
              </span>
              <span className="font-mono text-cyan-400 font-semibold text-[11px]">
                {feat.relative_percent !== undefined ? `${feat.relative_percent}%` : feat.importance.toFixed(4)}
              </span>
            </div>

            <div className="w-full h-2 rounded-full bg-slate-800/80 overflow-hidden border border-slate-700/40">
              <div
                style={{ width: `${Math.max(4, widthPct)}%` }}
                className="h-full rounded-full bg-gradient-to-r from-cyan-500 via-indigo-500 to-purple-500 group-hover:brightness-125 transition-all duration-300"
              />
            </div>
          </div>
        );
      })}
    </div>
  );
};

export default FeatureImportanceChart;
