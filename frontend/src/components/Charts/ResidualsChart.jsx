import React from 'react';

const ResidualsChart = ({ residuals }) => {
  if (!residuals || residuals.length === 0) {
    return <div className="text-sm text-slate-500 italic p-4">No residual error data available.</div>;
  }

  // Create 12 bins for error distribution histogram
  const minRes = Math.min(...residuals);
  const maxRes = Math.max(...residuals);
  const binCount = 12;
  const binWidth = (maxRes - minRes) / binCount || 1;

  const bins = Array(binCount).fill(0);
  residuals.forEach((r) => {
    const idx = Math.min(binCount - 1, Math.floor((r - minRes) / binWidth));
    bins[idx]++;
  });

  const maxFreq = Math.max(...bins, 1);

  return (
    <div className="w-full flex flex-col">
      <div className="flex items-center justify-between w-full mb-3">
        <span className="text-xs font-semibold uppercase tracking-wider text-slate-400">
          Residuals Error Distribution ($y - \hat{y}$)
        </span>
        <span className="text-xs text-emerald-400 font-mono">
          Mean Error: {(residuals.reduce((a, b) => a + b, 0) / residuals.length).toFixed(2)}
        </span>
      </div>

      <div className="h-44 flex items-end gap-1.5 pt-4 pb-2 px-2 border-b border-slate-800">
        {bins.map((freq, idx) => {
          const heightPct = Math.round((freq / maxFreq) * 100);
          const binStart = (minRes + idx * binWidth).toFixed(1);

          return (
            <div
              key={idx}
              className="flex-1 flex flex-col items-center group relative h-full justify-end"
            >
              <div
                style={{ height: `${Math.max(6, heightPct)}%` }}
                className="w-full bg-gradient-to-t from-cyan-600/70 to-cyan-400 rounded-t-md transition-all duration-300 group-hover:from-cyan-400 group-hover:to-white"
              />
              <div className="opacity-0 group-hover:opacity-100 transition-opacity absolute -top-8 bg-slate-800 text-[10px] text-white px-2 py-0.5 rounded shadow-lg border border-slate-700 pointer-events-none whitespace-nowrap z-10 font-mono">
                {`Count: ${freq} (Bin: ${binStart})`}
              </div>
            </div>
          );
        })}
      </div>

      <div className="flex justify-between items-center text-[10px] text-slate-400 mt-2 font-mono">
        <span>Underprediction ({minRes.toFixed(1)})</span>
        <span className="text-cyan-400 font-bold">0.0 (Optimal)</span>
        <span>Overprediction (+{maxRes.toFixed(1)})</span>
      </div>
    </div>
  );
};

export default ResidualsChart;
