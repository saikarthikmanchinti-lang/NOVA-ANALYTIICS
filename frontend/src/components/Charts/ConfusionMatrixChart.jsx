import React from 'react';

const ConfusionMatrixChart = ({ confusionMatrix }) => {
  if (!confusionMatrix || !confusionMatrix.matrix || !confusionMatrix.labels) {
    return <div className="text-sm text-slate-500 italic p-4">No confusion matrix data available.</div>;
  }

  const { matrix, labels } = confusionMatrix;
  const flatValues = matrix.flat();
  const maxVal = Math.max(...flatValues, 1);
  const total = flatValues.reduce((a, b) => a + b, 0);

  return (
    <div className="w-full flex flex-col items-center">
      <div className="text-xs font-semibold text-slate-400 mb-2 uppercase tracking-wider">
        Predicted Class (Horizontal) vs Actual Class (Vertical)
      </div>

      <div className="overflow-x-auto w-full flex justify-center">
        <table className="border-collapse text-center">
          <thead>
            <tr>
              <th className="p-2 text-xs font-mono text-slate-500">Actual \ Pred</th>
              {labels.map((lbl, idx) => (
                <th key={idx} className="p-2 text-xs font-semibold text-cyan-400 font-mono">
                  {lbl}
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {matrix.map((row, rIdx) => (
              <tr key={rIdx}>
                <td className="p-2 text-xs font-semibold text-purple-400 font-mono text-right pr-4">
                  {labels[rIdx]}
                </td>
                {row.map((val, cIdx) => {
                  const isDiagonal = rIdx === cIdx;
                  const intensity = Math.min(1, val / maxVal);
                  const pct = total > 0 ? ((val / total) * 100).toFixed(1) : 0;

                  return (
                    <td key={cIdx} className="p-1">
                      <div
                        className={`w-20 h-16 rounded-xl flex flex-col items-center justify-center border transition-all duration-200 hover:scale-105 ${
                          isDiagonal
                            ? 'border-emerald-500/50 text-emerald-300'
                            : 'border-slate-800 text-slate-400'
                        }`}
                        style={{
                          backgroundColor: isDiagonal
                            ? `rgba(16, 185, 129, ${0.15 + intensity * 0.45})`
                            : `rgba(244, 63, 94, ${intensity * 0.35})`,
                        }}
                      >
                        <span className="text-base font-bold font-mono">{val}</span>
                        <span className="text-[10px] opacity-75">{pct}%</span>
                      </div>
                    </td>
                  );
                })}
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="flex items-center gap-6 mt-4 text-xs text-slate-400">
        <div className="flex items-center gap-2">
          <div className="w-3 h-3 rounded bg-emerald-500/40 border border-emerald-500" />
          <span>True Positives / Negatives (Correct)</span>
        </div>
        <div className="flex items-center gap-2">
          <div className="w-3 h-3 rounded bg-rose-500/40 border border-rose-500" />
          <span>Classification Errors (False Pos / Neg)</span>
        </div>
      </div>
    </div>
  );
};

export default ConfusionMatrixChart;
