import io
import uuid
import pandas as pd
from fastapi import APIRouter, HTTPException, UploadFile, File, Form
from fastapi.responses import FileResponse, StreamingResponse
from pydantic import BaseModel
from typing import Dict, Any, List

from app.core.config import MODELS_DIR
from app.ml.pipeline import predict_single, predict_batch, load_model_artifact

router = APIRouter(prefix="/predict", tags=["Inference & Prediction"])

class SinglePredictRequest(BaseModel):
    model_id: str
    input_features: Dict[str, Any]

@router.post("/single")
def run_single_prediction(req: SinglePredictRequest):
    try:
        result = predict_single(req.model_id, req.input_features)
        return result
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/batch")
async def run_batch_prediction(model_id: str = Form(...), file: UploadFile = File(...)):
    try:
        if file.filename.endswith('.csv'):
            df = pd.read_csv(file.file)
        elif file.filename.endswith(('.xlsx', '.xls')):
            df = pd.read_excel(file.file)
        else:
            df = pd.read_csv(file.file)
            
        scored_df = predict_batch(model_id, df)
        
        # Format response
        preview = scored_df.head(25).to_dict(orient="records")
        return {
            "total_records_scored": len(scored_df),
            "columns": list(scored_df.columns),
            "preview": preview,
            "filename": f"nova_predictions_{file.filename}"
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Batch prediction error: {str(e)}")

@router.get("/export-model/{model_id}")
def export_model_artifact(model_id: str):
    file_path = MODELS_DIR / f"{model_id}.joblib"
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="Model file not found.")
    return FileResponse(
        path=file_path,
        filename=f"{model_id}.joblib",
        media_type="application/octet-stream"
    )

@router.get("/export-code/{model_id}")
def export_python_code(model_id: str):
    artifact = load_model_artifact(model_id)
    features = artifact["preprocessor"].feature_cols
    sample_input = {f: 0 for f in features}
    
    code = f'''"""
Nova Analytics - Standalone Python Inference Script
Model ID: {model_id}
Target: {artifact["target_col"]}
Problem Type: {artifact["problem_type"]}
Champion Model: {artifact["champion_name"]}
"""

import joblib
import pandas as pd

# 1. Load the trained Nova Analytics Pipeline
artifact = joblib.load("{model_id}.joblib")
model = artifact["model"]
preprocessor = artifact["preprocessor"]

# 2. Prepare single sample input
sample_data = {sample_input}

# 3. Transform features
X_sample = preprocessor.transform_single(sample_data)

# 4. Make prediction
prediction = model.predict(X_sample)[0]

# 5. Decode output
if "classification" in artifact["problem_type"]:
    class_label = preprocessor.classes_[int(prediction)] if preprocessor.classes_ else prediction
    print(f"Predicted Class: {{class_label}}")
    if hasattr(model, "predict_proba"):
        probs = model.predict_proba(X_sample)[0]
        print(f"Probabilities: {{dict(zip(preprocessor.classes_, probs))}}")
else:
    print(f"Predicted Value: {{prediction:.2f}}")
'''
    return {"code": code}
