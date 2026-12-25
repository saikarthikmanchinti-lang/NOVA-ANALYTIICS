import React, { useState } from 'react';
import { Bot, Sparkles, Send, User, Cpu, Award } from 'lucide-react';
import { useAutoML } from '../context/AutoMLContext';
import api from '../services/api';

const AIAssistantPage = () => {
  const { dataset, detection, championModel, trainingResults } = useAutoML();
  const [messages, setMessages] = useState([
    {
      sender: 'nova',
      text: 'Hello! I am your Nova AI Data Scientist Copilot. You can ask me to explain model performance, interpret R² / MAE / RMSE or Confusion Matrix metrics, recommend feature engineering strategies, or diagnose overfitting on your dataset.',
    },
  ]);
  const [inputQuery, setInputQuery] = useState('');
  const [loading, setLoading] = useState(false);

  const quickPrompts = [
    'Why was this champion model chosen?',
    'How should I interpret R², MAE, and RMSE?',
    'Which features had the highest predictive impact?',
    'How does Nova handle missing values and encoding?',
  ];

  const handleSend = async (queryText) => {
    const textToSend = queryText || inputQuery;
    if (!textToSend.trim()) return;

    const userMsg = { sender: 'user', text: textToSend };
    setMessages((prev) => [...prev, userMsg]);
    setInputQuery('');
    setLoading(true);

    const context = {
      dataset_name: dataset?.name,
      target_col: detection?.target_col,
      problem_type: detection?.problem_type,
      champion_name: championModel?.model_name,
      primary_metric_name: championModel?.primary_metric_name,
      primary_metric_value: championModel?.primary_metric_value,
      top_features: championModel?.feature_importance?.slice(0, 3).map((f) => f.feature),
    };

    try {
      const res = await api.askAI(textToSend, context);
      setMessages((prev) => [...prev, { sender: 'nova', text: res.data.reply }]);
    } catch (err) {
      setMessages((prev) => [
        ...prev,
        {
          sender: 'nova',
          text: 'I am currently processing offline. The AutoML engine uses cross-validation and feature scaling to ensure optimal generalization for your models.',
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="w-full max-w-4xl mx-auto space-y-6">
      <div>
        <h2 className="text-2xl font-black tracking-tight text-white flex items-center gap-2.5">
          <Bot className="w-6 h-6 text-purple-400" />
          Nova AI Data Science Copilot
        </h2>
        <p className="text-sm text-slate-400">
          Context-aware AI assistant for model explainability, feature diagnostics, and ML recommendations.
        </p>
      </div>

      {/* Context Badge */}
      {championModel && (
        <div className="flex items-center gap-3 p-3 bg-slate-900/80 border border-purple-500/30 rounded-2xl text-xs">
          <Sparkles className="w-4 h-4 text-purple-400" />
          <span className="text-slate-300">
            Active Context: Champion <span className="font-bold text-white">{championModel.model_name}</span> on{' '}
            <span className="font-bold text-cyan-300">{dataset?.name || 'Dataset'}</span> (
            {championModel.primary_metric_name}: {championModel.primary_metric_value})
          </span>
        </div>
      )}

      {/* Chat Box */}
      <div className="bg-slate-900/70 border border-slate-800/90 rounded-2xl shadow-xl flex flex-col h-[520px]">
        {/* Messages List */}
        <div className="flex-1 overflow-y-auto p-5 space-y-4">
          {messages.map((m, idx) => (
            <div
              key={idx}
              className={`flex items-start gap-3 ${
                m.sender === 'user' ? 'flex-row-reverse' : 'flex-row'
              }`}
            >
              <div
                className={`w-8 h-8 rounded-xl flex items-center justify-center flex-shrink-0 ${
                  m.sender === 'user'
                    ? 'bg-cyan-500 text-slate-950 font-bold'
                    : 'bg-purple-600/30 border border-purple-500 text-purple-300'
                }`}
              >
                {m.sender === 'user' ? <User className="w-4 h-4" /> : <Bot className="w-4 h-4" />}
              </div>

              <div
                className={`p-4 rounded-2xl max-w-[80%] text-sm leading-relaxed ${
                  m.sender === 'user'
                    ? 'bg-cyan-500/20 border border-cyan-500/40 text-white rounded-tr-none'
                    : 'bg-slate-950/80 border border-slate-800 text-slate-200 rounded-tl-none font-sans'
                }`}
              >
                {m.text}
              </div>
            </div>
          ))}

          {loading && (
            <div className="flex items-center gap-2 text-xs text-purple-400 p-2">
              <Sparkles className="w-3.5 h-3.5 animate-spin" />
              <span>Nova AI is analyzing...</span>
            </div>
          )}
        </div>

        {/* Quick Prompts */}
        <div className="px-5 py-2.5 border-t border-slate-800/60 flex items-center gap-2 overflow-x-auto">
          {quickPrompts.map((p, i) => (
            <button
              key={i}
              onClick={() => handleSend(p)}
              className="whitespace-nowrap px-3 py-1 rounded-full bg-slate-800 hover:bg-slate-700 text-[11px] text-slate-300 border border-slate-700 hover:border-purple-500 transition-all flex-shrink-0"
            >
              {p}
            </button>
          ))}
        </div>

        {/* Input Bar */}
        <div className="p-4 border-t border-slate-800 flex items-center gap-2">
          <input
            type="text"
            value={inputQuery}
            onChange={(e) => setInputQuery(e.target.value)}
            onKeyDown={(e) => e.key === 'Enter' && handleSend()}
            placeholder="Ask Nova AI about your models, metrics, or feature importance..."
            className="flex-1 bg-slate-950 border border-slate-800 focus:border-purple-500 rounded-xl px-4 py-2.5 text-sm text-white focus:outline-none"
          />
          <button
            onClick={() => handleSend()}
            disabled={!inputQuery.trim() || loading}
            className="p-2.5 rounded-xl bg-purple-600 hover:bg-purple-500 disabled:opacity-50 text-white transition-colors"
          >
            <Send className="w-4 h-4" />
          </button>
        </div>
      </div>
    </div>
  );
};

export default AIAssistantPage;
