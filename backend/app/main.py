import os
import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pathlib import Path

from app.api import auth, datasets, automl, predict, ai_assistant

BASE_DIR = Path(__file__).resolve().parent.parent.parent
PDF_REPORT_PATH = BASE_DIR / "Nova_Analytics_2.0_AI_ML_Project_Report.pdf"

# Configure FastAPI with Swagger UI exposed directly through /api/docs and OpenAPI at /api/openapi.json
app = FastAPI(
    title="Nova Analytics AutoML Engine",
    description="Enterprise AutoML Engine - Intelligent Problem Detection, Training, Diagnostics & Prediction",
    version="2.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json"
)

# Enable CORS for localhost frontend origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
        "*"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API Routers
app.include_router(auth.router, prefix="/api")
app.include_router(datasets.router, prefix="/api")
app.include_router(automl.router, prefix="/api")
app.include_router(predict.router, prefix="/api")
app.include_router(ai_assistant.router, prefix="/api")

# Report endpoints
@app.get("/api/reports/info")
def get_report_info():
    return {
        "title": "NOVA ANALYTICS 2.0: AN AI-POWERED AUTOMATED MACHINE LEARNING AND DATA ANALYTICS PLATFORM",
        "student_name": "MANCHINTI SAI KARTHIK REDDY",
        "roll_number": "NC.AI.U4AID25062",
        "degree": "B.Tech in Artificial Intelligence & Machine Learning",
        "academic_year": "2025–2026",
        "total_pages": 20,
        "pdf_available": PDF_REPORT_PATH.exists(),
        "pdf_size_bytes": PDF_REPORT_PATH.stat().st_size if PDF_REPORT_PATH.exists() else 0,
        "filename": "Nova_Analytics_2.0_AI_ML_Project_Report.pdf"
    }

@app.get("/api/reports/download")
def download_pdf_report():
    if not PDF_REPORT_PATH.exists():
        raise HTTPException(status_code=404, detail="PDF project report not found.")
    return FileResponse(
        path=PDF_REPORT_PATH,
        filename="Nova_Analytics_2.0_AI_ML_Project_Report.pdf",
        media_type="application/pdf"
    )

# Root & Health Check endpoints (available both at root and under /api/)
@app.get("/")
@app.get("/api")
def root():
    return {
        "platform": "Nova Analytics",
        "status": "Online",
        "version": "2.0.0",
        "engine": "AutoML Core with Scikit-Learn",
        "docs": "/api/docs"
    }

@app.get("/health")
@app.get("/api/health")
def health_check():
    return {"status": "healthy", "service": "nova-analytics-backend"}

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
