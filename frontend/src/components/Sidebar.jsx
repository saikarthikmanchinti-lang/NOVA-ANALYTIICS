import React from 'react';
import {
  Zap,
  Database,
  Trophy,
  Sparkles,
  Bot,
  Activity,
  Layers,
  Settings,
  HelpCircle,
  Cpu,
  FileText,
} from 'lucide-react';
import { useAutoML } from '../context/AutoMLContext';

const NAV_ITEMS = [
  { id: 'automl', label: 'AutoML Studio', icon: Zap, badge: 'Core Pipeline' },
  { id: 'datasets', label: 'Dataset Center', icon: Database, badge: null },
  { id: 'models', label: 'Leaderboard & Models', icon: Trophy, badge: null },
  { id: 'predict', label: 'Live Prediction', icon: Cpu, badge: 'Real-time' },
  { id: 'ai-assistant', label: 'Nova AI Copilot', icon: Bot, badge: 'Intelligence' },
  { id: 'reports', label: 'Project Report', icon: FileText, badge: '20 Pages' },
];

const Sidebar = ({ activePage, setActivePage }) => {
  const { currentStep, dataset, championModel } = useAutoML();

  return (
    <aside className="w-64 bg-[#070a13]/90 backdrop-blur-xl border-r border-slate-800/80 p-4 flex flex-col justify-between hidden md:flex min-h-[calc(100vh-61px)]">
      <div className="space-y-6">
        {/* Navigation Group */}
        <div>
          <div className="text-[10px] font-bold uppercase tracking-wider text-slate-400 px-3 mb-2">
            Main Workspace
          </div>
          <nav className="space-y-1">
            {NAV_ITEMS.map((item) => {
              const Icon = item.icon;
              const isActive = activePage === item.id;

              return (
                <button
                  key={item.id}
                  onClick={() => setActivePage(item.id)}
                  className={`w-full flex items-center justify-between px-3.5 py-2.5 rounded-xl text-sm font-semibold transition-all duration-200 ${
                    isActive
                      ? 'bg-gradient-to-r from-cyan-500/20 to-blue-600/20 text-cyan-300 border border-cyan-500/40 shadow-lg shadow-cyan-500/10'
                      : 'text-slate-400 hover:text-slate-200 hover:bg-slate-800/50'
                  }`}
                >
                  <div className="flex items-center gap-3">
                    <Icon className={`w-4 h-4 ${isActive ? 'text-cyan-400' : 'text-slate-400'}`} />
                    <span>{item.label}</span>
                  </div>
                  {item.badge && (
                    <span
                      className={`text-[10px] font-mono px-2 py-0.5 rounded-full ${
                        isActive
                          ? 'bg-cyan-500/20 text-cyan-300 border border-cyan-500/30'
                          : 'bg-slate-800 text-slate-400 border border-slate-700'
                      }`}
                    >
                      {item.badge}
                    </span>
                  )}
                </button>
              );
            })}
          </nav>
        </div>

        {/* Live AutoML Pipeline Status Card */}
        <div className="bg-slate-900/80 border border-slate-800/80 rounded-2xl p-3.5 shadow-md">
          <div className="flex items-center justify-between mb-2">
            <span className="text-[11px] font-bold text-slate-300 uppercase tracking-wider">
              Pipeline Status
            </span>
            <span className="text-[10px] font-mono text-cyan-400">Step {currentStep}/6</span>
          </div>

          <div className="w-full bg-slate-800 h-1.5 rounded-full overflow-hidden mb-3">
            <div
              className="bg-gradient-to-r from-cyan-400 to-purple-500 h-full transition-all duration-500"
              style={{ width: `${(currentStep / 6) * 100}%` }}
            />
          </div>

          <div className="space-y-1.5 text-xs">
            <div className="flex justify-between text-slate-400">
              <span>Dataset:</span>
              <span className="font-semibold text-slate-200 truncate max-w-[110px]">
                {dataset ? dataset.name : 'None'}
              </span>
            </div>
            <div className="flex justify-between text-slate-400">
              <span>Champion:</span>
              <span className="font-semibold text-purple-300 truncate max-w-[110px]">
                {championModel ? championModel.model_name : 'Pending'}
              </span>
            </div>
          </div>
        </div>
      </div>

      {/* System info bottom */}
      <div className="pt-4 border-t border-slate-800/80">
        <div className="flex items-center justify-between text-xs text-slate-400">
          <div className="flex items-center gap-1.5">
            <Activity className="w-3.5 h-3.5 text-emerald-400" />
            <span>FastAPI Engine</span>
          </div>
          <span className="font-mono text-[11px] text-cyan-400">v2.0.0</span>
        </div>
      </div>
    </aside>
  );
};

export default Sidebar;
