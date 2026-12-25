import React from 'react';

const MetricCard = ({ title, value, unit = '', subtitle, icon: Icon, color = 'cyan', badge }) => {
  const colorMap = {
    cyan: 'border-cyan-500/30 text-cyan-400 bg-cyan-500/10',
    purple: 'border-purple-500/30 text-purple-400 bg-purple-500/10',
    emerald: 'border-emerald-500/30 text-emerald-400 bg-emerald-500/10',
    amber: 'border-amber-500/30 text-amber-400 bg-amber-500/10',
    rose: 'border-rose-500/30 text-rose-400 bg-rose-500/10',
    blue: 'border-blue-500/30 text-blue-400 bg-blue-500/10',
  };

  return (
    <div className="relative overflow-hidden bg-slate-900/70 border border-slate-800/90 hover:border-slate-700/90 transition-all duration-300 rounded-2xl p-5 shadow-lg group">
      <div className="flex items-center justify-between mb-3">
        <span className="text-xs font-semibold uppercase tracking-wider text-slate-400">{title}</span>
        {Icon && (
          <div className={`p-2 rounded-xl ${colorMap[color] || colorMap.cyan}`}>
            <Icon className="w-4 h-4" />
          </div>
        )}
      </div>

      <div className="flex items-baseline gap-1.5 mb-1">
        <span className="text-2xl md:text-3xl font-extrabold text-white tracking-tight font-mono">
          {value !== undefined && value !== null ? value : '—'}
        </span>
        {unit && <span className="text-sm font-semibold text-slate-400">{unit}</span>}
      </div>

      <div className="flex items-center justify-between text-xs text-slate-400 mt-2">
        <span>{subtitle}</span>
        {badge && (
          <span className="text-[10px] px-2 py-0.5 rounded-full bg-slate-800 text-slate-300 border border-slate-700 font-medium">
            {badge}
          </span>
        )}
      </div>

      {/* Subtle bottom glowing line */}
      <div className="absolute bottom-0 left-0 right-0 h-[2px] bg-gradient-to-r from-transparent via-cyan-500/40 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-300" />
    </div>
  );
};

export default MetricCard;
