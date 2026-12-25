import React from 'react';
import { Upload, Target, Cpu, GitBranch, Play, BarChart3, Sparkles, CheckCircle2 } from 'lucide-react';
import { useAutoML } from '../context/AutoMLContext';

const STEPS = [
  { id: 1, name: 'Upload Dataset', icon: Upload, desc: 'CSV, Excel or Sample Data' },
  { id: 2, name: 'Select Target', icon: Target, desc: 'Choose target variable (y)' },
  { id: 3, name: 'Nova Detects', icon: Cpu, desc: 'AI Problem Detection' },
  { id: 4, name: 'Configure & Train', icon: Play, desc: 'AutoML Multi-Model Suite' },
  { id: 5, name: 'Accuracy & Diagnostics', icon: BarChart3, desc: 'R² / MAE / RMSE / Confusion' },
  { id: 6, name: 'Live Prediction', icon: Sparkles, desc: 'Inference & Export Engine' },
];

const StepWizard = () => {
  const { currentStep, setCurrentStep, dataset, targetCol, detection, trainingResults } = useAutoML();

  const isStepAccessible = (stepId) => {
    if (stepId === 1) return true;
    if (stepId === 2) return !!dataset;
    if (stepId === 3) return !!dataset && !!targetCol;
    if (stepId === 4) return !!dataset && !!targetCol && !!detection;
    if (stepId === 5) return !!trainingResults;
    if (stepId === 6) return !!trainingResults;
    return false;
  };

  return (
    <div className="w-full bg-slate-900/60 backdrop-blur-md border border-slate-800/80 rounded-2xl p-4 mb-6 shadow-2xl">
      <div className="flex flex-col md:flex-row items-center justify-between gap-3 overflow-x-auto py-1">
        {STEPS.map((step, idx) => {
          const Icon = step.icon;
          const isActive = currentStep === step.id;
          const isCompleted = currentStep > step.id && isStepAccessible(step.id);
          const canClick = isStepAccessible(step.id);

          return (
            <React.Fragment key={step.id}>
              <button
                disabled={!canClick}
                onClick={() => setCurrentStep(step.id)}
                className={`flex items-center gap-3 px-4 py-2.5 rounded-xl transition-all duration-300 text-left min-w-[180px] md:min-w-0 flex-1 ${
                  isActive
                    ? 'bg-gradient-to-r from-cyan-500/20 to-blue-600/20 border border-cyan-500/50 shadow-lg shadow-cyan-500/10'
                    : isCompleted
                    ? 'bg-slate-800/40 border border-emerald-500/30 text-slate-300 hover:bg-slate-800/80'
                    : 'bg-slate-900/30 border border-slate-800/40 opacity-50 cursor-not-allowed text-slate-500'
                }`}
              >
                <div
                  className={`w-9 h-9 rounded-lg flex items-center justify-center transition-all ${
                    isActive
                      ? 'bg-cyan-500 text-slate-950 font-bold shadow-md shadow-cyan-500/40'
                      : isCompleted
                      ? 'bg-emerald-500/20 text-emerald-400 border border-emerald-500/40'
                      : 'bg-slate-800 text-slate-500'
                  }`}
                >
                  {isCompleted ? <CheckCircle2 className="w-5 h-5" /> : <Icon className="w-4 h-4" />}
                </div>

                <div className="flex flex-col">
                  <span className="text-[10px] font-semibold uppercase tracking-wider text-slate-400">
                    Step 0{step.id}
                  </span>
                  <span
                    className={`text-xs font-bold leading-tight ${
                      isActive ? 'text-cyan-300' : isCompleted ? 'text-slate-200' : 'text-slate-500'
                    }`}
                  >
                    {step.name}
                  </span>
                </div>
              </button>

              {idx < STEPS.length - 1 && (
                <div className="hidden md:flex items-center text-slate-700">
                  <div className="w-3 h-[2px] bg-slate-800" />
                </div>
              )}
            </React.Fragment>
          );
        })}
      </div>
    </div>
  );
};

export default StepWizard;
