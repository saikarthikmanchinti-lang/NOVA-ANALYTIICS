import React, { useState, useEffect } from 'react';
import { Sparkles, Activity, ShieldCheck, Database, Layers, LogOut, Terminal, Bell } from 'lucide-react';
import { useAuth } from '../context/AuthContext';
import { useAutoML } from '../context/AutoMLContext';
import axios from 'axios';

const Navbar = ({ activePage, setActivePage }) => {
  const { user, logout } = useAuth();
  const { dataset, championModel } = useAutoML();
  const [apiStatus, setApiStatus] = useState('checking');

  useEffect(() => {
    const checkBackend = async () => {
      try {
        await axios.get('/api/health', { timeout: 2000 });
        setApiStatus('online');
      } catch (err) {
        setApiStatus('offline');
      }
    };
    checkBackend();
    const interval = setInterval(checkBackend, 10000);
    return () => clearInterval(interval);
  }, []);

  return (
    <header className="sticky top-0 z-40 w-full bg-[#070a13]/85 backdrop-blur-xl border-b border-slate-800/80 px-4 md:px-6 py-3">
      <div className="flex items-center justify-between">
        {/* Brand */}
        <div className="flex items-center gap-3 cursor-pointer" onClick={() => setActivePage('automl')}>
          <div className="w-10 h-10 rounded-xl bg-gradient-to-tr from-cyan-500 via-indigo-600 to-purple-600 flex items-center justify-center shadow-lg shadow-cyan-500/25 ring-1 ring-white/20">
            <Sparkles className="w-5 h-5 text-white" />
          </div>
          <div>
            <div className="flex items-center gap-2">
              <span className="text-lg font-black tracking-tight text-white font-sans">NOVA</span>
              <span className="text-xs font-mono font-bold px-1.5 py-0.5 rounded bg-cyan-500/10 text-cyan-400 border border-cyan-500/30">
                ANALYTICS 2.0
              </span>
            </div>
            <p className="text-[10px] text-slate-400 font-medium">Enterprise AutoML & Predictive Platform</p>
          </div>
        </div>

        {/* Center Live Session Indicators */}
        <div className="hidden lg:flex items-center gap-4 bg-slate-900/80 border border-slate-800/90 rounded-full px-4 py-1.5 text-xs">
          <div className="flex items-center gap-2">
            <span
              className={`w-2 h-2 rounded-full ${
                apiStatus === 'online' ? 'bg-emerald-400 animate-pulse' : 'bg-rose-500'
              }`}
            />
            <span className="text-slate-300 font-medium">
              API: <span className="font-mono text-cyan-400">{apiStatus === 'online' ? 'Connected' : 'Offline'}</span>
            </span>
          </div>

          <div className="w-[1px] h-3.5 bg-slate-700" />

          <div className="flex items-center gap-2 text-slate-300">
            <Database className="w-3.5 h-3.5 text-cyan-400" />
            <span>
              Dataset: <span className="font-semibold text-white">{dataset ? dataset.name : 'No Active Set'}</span>
            </span>
          </div>

          {championModel && (
            <>
              <div className="w-[1px] h-3.5 bg-slate-700" />
              <div className="flex items-center gap-2 text-slate-300">
                <Layers className="w-3.5 h-3.5 text-purple-400" />
                <span>
                  Champion: <span className="font-semibold text-purple-300">{championModel.model_name}</span>
                </span>
              </div>
            </>
          )}
        </div>

        {/* Right User & Quick Actions */}
        <div className="flex items-center gap-2 md:gap-3">
          <a
            href="/api/docs"
            target="_blank"
            rel="noopener noreferrer"
            title="Interactive Swagger API Documentation"
            className="hidden sm:flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-slate-900/80 border border-slate-700/60 text-slate-300 hover:text-cyan-400 hover:border-cyan-500/50 text-xs font-semibold transition-all shadow-sm"
          >
            <Terminal className="w-3.5 h-3.5 text-cyan-400" />
            <span>API Docs</span>
          </a>

          <button
            onClick={() => setActivePage('reports')}
            className={`flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold transition-all shadow-sm ${
              activePage === 'reports'
                ? 'bg-cyan-500/20 text-cyan-300 border border-cyan-500/50 shadow-cyan-500/10'
                : 'bg-slate-900/80 border border-slate-700/60 text-slate-300 hover:text-white hover:border-slate-600'
            }`}
          >
            <span>Project Report</span>
          </button>

          <button
            onClick={() => setActivePage('ai-assistant')}
            className="flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-gradient-to-r from-purple-500/20 to-indigo-500/20 border border-purple-500/40 text-purple-300 hover:text-white text-xs font-semibold hover:border-purple-400 transition-all shadow-sm"
          >
            <Sparkles className="w-3.5 h-3.5 text-purple-400" />
            <span>AI Copilot</span>
          </button>

          {/* User Profile Badge */}
          {user && (
            <div className="flex items-center gap-2.5 pl-2 border-l border-slate-800">
              <img
                src={user.avatar}
                alt={user.username}
                className="w-8 h-8 rounded-full border border-cyan-500/40 bg-slate-800"
              />
              <div className="hidden md:flex flex-col text-left">
                <span className="text-xs font-bold text-white leading-tight">{user.username}</span>
                <span className="text-[10px] text-slate-400 leading-tight">{user.role}</span>
              </div>
              <button
                onClick={logout}
                title="Sign Out"
                className="p-1.5 rounded-lg text-slate-400 hover:text-rose-400 hover:bg-slate-800/80 transition-colors ml-1"
              >
                <LogOut className="w-4 h-4" />
              </button>
            </div>
          )}
        </div>
      </div>
    </header>
  );
};

export default Navbar;
