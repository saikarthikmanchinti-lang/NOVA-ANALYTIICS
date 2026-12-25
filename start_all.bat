@echo off
echo ========================================================
echo        NOVA ANALYTICS 2.0 - AUTOML & PREDICTIVE PLATFORM
echo ========================================================
echo.
echo [1/2] Launching Internal FastAPI Backend Engine (Port 8000)...
start "Nova Analytics Internal Backend" cmd /k "python backend/run.py"

echo [2/2] Launching React + Vite Unified Web Application (Port 5173)...
start "Nova Analytics Frontend" cmd /k "cd frontend && npm run dev"

echo.
echo ========================================================
echo   UNIFIED WEB APPLICATION READY!
echo.
echo   Open your browser to:
echo   --> http://localhost:5173
echo.
echo   Features accessible via localhost:5173:
echo   - AutoML Studio & Dataset Center
echo   - Model Leaderboards & Diagnostics
echo   - Live Prediction & Nova AI Copilot
echo   - Official 20-Page Project Report (/api/reports/download)
echo   - Interactive API Swagger Docs (http://localhost:5173/api/docs)
echo ========================================================
echo.

:: Optionally open the browser automatically
timeout /t 3 >nul
start http://localhost:5173
