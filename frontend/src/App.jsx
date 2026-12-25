import React, { useState } from 'react';
import { AuthProvider, useAuth } from './context/AuthContext';
import { AutoMLProvider } from './context/AutoMLContext';
import ThreeBackground from './components/ThreeBackground';
import Navbar from './components/Navbar';
import Sidebar from './components/Sidebar';
import AutoMLStudio from './pages/AutoMLStudio';
import DatasetsPage from './pages/DatasetsPage';
import ModelsPage from './pages/ModelsPage';
import PredictPage from './pages/PredictPage';
import AIAssistantPage from './pages/AIAssistantPage';
import ReportsPage from './pages/ReportsPage';
import LoginPage from './pages/LoginPage';

const MainLayout = () => {
  const { isAuthenticated } = useAuth();
  const [activePage, setActivePage] = useState('automl'); // 'automl', 'datasets', 'models', 'predict', 'ai-assistant', 'reports'

  if (!isAuthenticated) {
    return <LoginPage />;
  }

  return (
    <div className="relative min-h-screen flex flex-col bg-[#070a13] text-slate-100 overflow-x-hidden font-sans">
      {/* 3D Cosmos Interactive Background */}
      <ThreeBackground />

      {/* Top Header Navbar */}
      <Navbar activePage={activePage} setActivePage={setActivePage} />

      {/* Main Body with Sidebar + Content */}
      <div className="flex-1 flex relative z-10">
        <Sidebar activePage={activePage} setActivePage={setActivePage} />

        <main className="flex-1 p-4 md:p-6 lg:p-8 overflow-y-auto max-w-full">
          {activePage === 'automl' && <AutoMLStudio />}
          {activePage === 'datasets' && <DatasetsPage setActivePage={setActivePage} />}
          {activePage === 'models' && <ModelsPage setActivePage={setActivePage} />}
          {activePage === 'predict' && <PredictPage setActivePage={setActivePage} />}
          {activePage === 'ai-assistant' && <AIAssistantPage />}
          {activePage === 'reports' && <ReportsPage />}
        </main>
      </div>
    </div>
  );
};

function App() {
  return (
    <AuthProvider>
      <AutoMLProvider>
        <MainLayout />
      </AutoMLProvider>
    </AuthProvider>
  );
}

export default App;
