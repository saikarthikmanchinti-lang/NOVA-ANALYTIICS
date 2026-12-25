import os
import uuid
import pandas as pd
import numpy as np
from pathlib import Path
from typing import List, Dict, Any, Optional
from fastapi import APIRouter, UploadFile, File, HTTPException, Query
from pydantic import BaseModel

from app.core.config import UPLOAD_DIR, SAMPLE_DIR

router = APIRouter(prefix="/datasets", tags=["Datasets"])

DATASET_CACHE: Dict[str, pd.DataFrame] = {}

def get_dataframe(dataset_id: str) -> pd.DataFrame:
    if dataset_id in DATASET_CACHE:
        return DATASET_CACHE[dataset_id]
        
    file_path = UPLOAD_DIR / f"{dataset_id}.csv"
    if file_path.exists():
        df = pd.read_csv(file_path)
        DATASET_CACHE[dataset_id] = df
        return df
        
    sample_path = SAMPLE_DIR / f"{dataset_id}.csv"
    if sample_path.exists():
        df = pd.read_csv(sample_path)
        DATASET_CACHE[dataset_id] = df
        return df
        
    raise HTTPException(status_code=404, detail=f"Dataset '{dataset_id}' not found.")

def profile_dataframe(df: pd.DataFrame, dataset_id: str, name: str) -> Dict[str, Any]:
    total_rows, total_cols = df.shape
    missing_cells = int(df.isna().sum().sum())
    total_cells = max(total_rows * total_cols, 1)
    missing_percentage = round((missing_cells / total_cells) * 100, 2)
    
    columns_info = []
    for col in df.columns:
        is_num = pd.api.types.is_numeric_dtype(df[col])
        missing_count = int(df[col].isna().sum())
        unique_count = int(df[col].nunique())
        
        info = {
            "name": str(col),
            "dtype": str(df[col].dtype),
            "is_numeric": is_num,
            "missing_count": missing_count,
            "missing_percent": round((missing_count / max(total_rows, 1)) * 100, 1),
            "unique_count": unique_count,
            "sample_values": [str(v) for v in df[col].dropna().head(4).tolist()]
        }
        
        if is_num:
            info["min"] = float(df[col].min()) if not df[col].empty else None
            info["max"] = float(df[col].max()) if not df[col].empty else None
            info["mean"] = round(float(df[col].mean()), 2) if not df[col].empty else None
            info["std"] = round(float(df[col].std()), 2) if not df[col].empty else None
        else:
            top_val = df[col].mode().iloc[0] if not df[col].mode().empty else None
            info["top_category"] = str(top_val) if top_val is not None else None
            
        columns_info.append(info)
        
    # Replace NaN/inf with None for JSON serialization
    preview_df = df.head(20).copy()
    preview_df = preview_df.replace({np.nan: None, np.inf: None, -np.inf: None})
    preview_rows = preview_df.to_dict(orient="records")
    
    return {
        "dataset_id": dataset_id,
        "name": name,
        "total_rows": total_rows,
        "total_cols": total_cols,
        "missing_cells": missing_cells,
        "missing_percentage": missing_percentage,
        "memory_usage_kb": round(float(df.memory_usage(deep=True).sum() / 1024), 2),
        "columns": columns_info,
        "column_names": list(df.columns),
        "preview": preview_rows
    }

@router.post("/upload")
async def upload_dataset(file: UploadFile = File(...)):
    if not file.filename.endswith(('.csv', '.xlsx', '.xls', '.json', '.parquet')):
        raise HTTPException(status_code=400, detail="Unsupported file format. Please upload CSV, Excel, or JSON.")
        
    dataset_id = f"ds_{uuid.uuid4().hex[:8]}"
    
    try:
        if file.filename.endswith('.csv'):
            df = pd.read_csv(file.file)
        elif file.filename.endswith(('.xlsx', '.xls')):
            df = pd.read_excel(file.file)
        elif file.filename.endswith('.json'):
            df = pd.read_json(file.file)
        elif file.filename.endswith('.parquet'):
            df = pd.read_parquet(file.file)
        else:
            df = pd.read_csv(file.file)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Failed to parse dataset file: {str(e)}")
        
    # Save standard CSV
    save_path = UPLOAD_DIR / f"{dataset_id}.csv"
    df.to_csv(save_path, index=False)
    DATASET_CACHE[dataset_id] = df
    
    return profile_dataframe(df, dataset_id, file.filename)

@router.get("/samples")
def list_sample_datasets():
    samples = [
        {
            "id": "housing_regression",
            "name": "California Housing Valuation",
            "task": "Regression",
            "badge": "Numerical Prediction",
            "description": "Predict house prices based on square footage, bedrooms, location, age, and garage capacity.",
            "target": "Price_USD",
            "rows": 350,
            "cols": 8
        },
        {
            "id": "customer_churn_classification",
            "name": "Telecom Customer Churn",
            "task": "Binary Classification",
            "badge": "Churn Risk Detection",
            "description": "Predict whether a subscriber will churn based on contract type, monthly charges, tenure, and support tickets.",
            "target": "Churn",
            "rows": 400,
            "cols": 9
        },
        {
            "id": "customer_tier_multiclass",
            "name": "VIP Customer Loyalty Tier",
            "task": "Multi-Class Classification",
            "badge": "Customer Segmentation",
            "description": "Classify customers into Bronze, Silver, Gold, or Platinum loyalty tiers based on income and spend velocity.",
            "target": "CustomerTier",
            "rows": 350,
            "cols": 5
        },
        {
            "id": "heart_disease_classification",
            "name": "Cardiovascular Health Risk",
            "task": "Binary Classification",
            "badge": "Clinical Health Diagnosis",
            "description": "Predict heart disease risk from biometric indicators: BP, cholesterol, resting heart rate, and angina.",
            "target": "HeartDisease",
            "rows": 300,
            "cols": 7
        }
    ]
    return {"samples": samples}

@router.post("/load-sample/{sample_id}")
def load_sample_dataset(sample_id: str):
    file_path = SAMPLE_DIR / f"{sample_id}.csv"
    if not file_path.exists():
        raise HTTPException(status_code=404, detail=f"Sample dataset '{sample_id}' not found.")
        
    df = pd.read_csv(file_path)
    dataset_id = f"sample_{sample_id}"
    DATASET_CACHE[dataset_id] = df
    
    return profile_dataframe(df, dataset_id, sample_id.replace("_", " ").title())

@router.get("/{dataset_id}/profile")
def get_dataset_profile(dataset_id: str):
    df = get_dataframe(dataset_id)
    return profile_dataframe(df, dataset_id, dataset_id)

@router.get("/{dataset_id}/preview")
def get_dataset_preview(dataset_id: str, limit: int = Query(50, le=200)):
    df = get_dataframe(dataset_id)
    preview_df = df.head(limit).replace({np.nan: None, np.inf: None, -np.inf: None})
    return {
        "dataset_id": dataset_id,
        "rows": preview_df.to_dict(orient="records"),
        "total_rows": len(df),
        "columns": list(df.columns)
    }
