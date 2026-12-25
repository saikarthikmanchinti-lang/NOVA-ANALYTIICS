import React from 'react';

const RocCurveChart = ({ rocCurve, aucScore }) => {
  if (!rocCurve || rocCurve.length === 0) {
    return <div className="text-sm text-slate-500 italic p-4">No ROC curve data available for this model.</div>;
  }

  // Generate SVG path for ROC curve (coordinates in 0..1 mapped to 0..260 viewBox)
  const width = 280;
  const height = 240;
  const padding = 35;
  const plotW = width - padding * 2;
  const plotH = height - padding * 2;

  const points = rocCurve.map((p) => {
    const x = padding + p.fpr * plotW;
    const y = padding + (1 - p.tpr) * plotH;
    return `${x},${y}`;
  });

  const pathD = `M ${padding} ${padding + plotH} ` + points.map((pt) => `L ${pt}`).join(' ') + ` L ${padding + plotW} ${padding}`;
  const fillD = pathD + ` L ${padding + plotW} ${padding + plotH} Z`;

  return (
    <div className="w-full flex flex-col items-center">
      <div className="flex items-center justify-between w-full mb-2">
        <span className="text-xs font-semibold uppercase tracking-wider text-slate-400">
          ROC Curve (Receiver Operating Characteristic)
        </span>
        {aucScore !== null && aucScore !== undefined && (
          <span className="text-xs font-mono font-bold px-2 py-0.5 rounded bg-cyan-500/20 text-cyan-300 border border-cyan-500/30">
            AUC = {aucScore}
          </span>
        )}
      </div>

      <svg viewBox={`0 0 ${width} ${height}`} className="w-full max-w-[340px] overflow-visible">
        <defs>
          <linearGradient id="rocGrad" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stopColor="#06b6d4" stopOpacity="0.35" />
            <stop offset="100%" stopColor="#06b6d4" stopOpacity="0.02" />
          </linearGradient>
        </defs>

        {/* Background Grid */}
        <line x1={padding} y1={padding} x2={padding + plotW} y2={padding} stroke="#1e293b" strokeDasharray="3 3" />
        <line x1={padding} y1={padding + plotH / 2} x2={padding + plotW} y2={padding + plotH / 2} stroke="#1e293b" strokeDasharray="3 3" />
        <line x1={padding} y1={padding + plotH} x2={padding + plotW} y2={padding + plotH} stroke="#334155" />
        <line x1={padding} y1={padding} x2={padding} y2={padding + plotH} stroke="#334155" />
        <line x1={padding + plotW / 2} y1={padding} x2={padding + plotW / 2} y2={padding + plotH} stroke="#1e293b" strokeDasharray="3 3" />
        <line x1={padding + plotW} y1={padding} x2={padding + plotW} y2={padding + plotH} stroke="#1e293b" strokeDasharray="3 3" />

        {/* Diagonal Baseline (Random Guess y = x) */}
        <line
          x1={padding}
          y1={padding + plotH}
          x2={padding + plotW}
          y2={padding}
          stroke="#64748b"
          strokeDasharray="4 4"
          strokeWidth="1.5"
        />

        {/* AUC Area Fill */}
        <path d={fillD} fill="url(#rocGrad)" />

        {/* ROC Curve Line */}
        <path d={pathD} fill="none" stroke="#38bdf8" strokeWidth="2.5" strokeLinecap="round" />

        {/* Axis Labels */}
        <text x={padding + plotW / 2} y={height - 5} fill="#94a3b8" fontSize="10" textAnchor="middle">
          False Positive Rate (1 - Specificity)
        </text>
        <text
          x={12}
          y={padding + plotH / 2}
          fill="#94a3b8"
          fontSize="10"
          textAnchor="middle"
          transform={`rotate(-90 12 ${padding + plotH / 2})`}
        >
          True Positive Rate (Sensitivity)
        </text>
      </svg>
    </div>
  );
};

export default RocCurveChart;
