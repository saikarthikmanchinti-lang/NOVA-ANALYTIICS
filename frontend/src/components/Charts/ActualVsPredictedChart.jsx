import React from 'react';

const ActualVsPredictedChart = ({ actualVsPredicted }) => {
  if (!actualVsPredicted || actualVsPredicted.length === 0) {
    return <div className="text-sm text-slate-500 italic p-4">No prediction scatter data available.</div>;
  }

  const allActuals = actualVsPredicted.map((d) => d.actual);
  const allPreds = actualVsPredicted.map((d) => d.predicted);
  const minVal = Math.min(...allActuals, ...allPreds);
  const maxVal = Math.max(...allActuals, ...allPreds);
  const range = maxVal - minVal || 1;

  const width = 340;
  const height = 260;
  const padding = 45;
  const plotW = width - padding * 2;
  const plotH = height - padding * 2;

  const getX = (val) => padding + ((val - minVal) / range) * plotW;
  const getY = (val) => padding + plotH - ((val - minVal) / range) * plotH;

  return (
    <div className="w-full flex flex-col items-center">
      <div className="flex items-center justify-between w-full mb-2">
        <span className="text-xs font-semibold uppercase tracking-wider text-slate-400">
          Actual vs. Predicted Target Values
        </span>
        <span className="text-xs text-slate-400">
          Ideal Fit Line: <span className="text-cyan-400 font-mono">y = x</span>
        </span>
      </div>

      <svg viewBox={`0 0 ${width} ${height}`} className="w-full max-w-[380px] overflow-visible">
        {/* Grid lines */}
        <line x1={padding} y1={padding} x2={padding + plotW} y2={padding} stroke="#1e293b" strokeDasharray="2 2" />
        <line x1={padding} y1={padding + plotH} x2={padding + plotW} y2={padding + plotH} stroke="#334155" />
        <line x1={padding} y1={padding} x2={padding} y2={padding + plotH} stroke="#334155" />
        <line x1={padding + plotW} y1={padding} x2={padding + plotW} y2={padding + plotH} stroke="#1e293b" strokeDasharray="2 2" />

        {/* 45-Degree Perfect Prediction Line */}
        <line
          x1={getX(minVal)}
          y1={getY(minVal)}
          x2={getX(maxVal)}
          y2={getY(maxVal)}
          stroke="#06b6d4"
          strokeWidth="1.5"
          strokeDasharray="4 4"
        />

        {/* Data points */}
        {actualVsPredicted.map((d, i) => {
          const cx = getX(d.actual);
          const cy = getY(d.predicted);
          const errorRatio = Math.min(1, Math.abs(d.residual) / (range * 0.15 || 1));
          
          return (
            <circle
              key={i}
              cx={cx}
              cy={cy}
              r="3.5"
              fill={errorRatio > 0.5 ? '#f43f5e' : '#38bdf8'}
              opacity="0.8"
              className="hover:r-5 hover:opacity-100 transition-all cursor-pointer"
            >
              <title>{`Actual: ${d.actual} | Predicted: ${d.predicted} | Residual: ${d.residual}`}</title>
            </circle>
          );
        })}

        {/* Axis Labels */}
        <text x={padding + plotW / 2} y={height - 8} fill="#94a3b8" fontSize="10" textAnchor="middle">
          Ground Truth Actual Values
        </text>
        <text
          x={12}
          y={padding + plotH / 2}
          fill="#94a3b8"
          fontSize="10"
          textAnchor="middle"
          transform={`rotate(-90 12 ${padding + plotH / 2})`}
        >
          Model Predicted Values
        </text>
      </svg>
    </div>
  );
};

export default ActualVsPredictedChart;
