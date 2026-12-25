import joblib
from pathlib import Path
from typing import Dict, Any, List, Optional
import pandas as pd
import numpy as np

from app.core.config import MODELS_DIR

def load_model_artifact(model_id: str) -> Dict[str, Any]:
    file_path = MODELS_DIR / f"{model_id}.joblib"
    if not file_path.exists():
        raise FileNotFoundError(f"Model '{model_id}' not found.")
    return joblib.load(file_path)

def list_saved_models() -> List[Dict[str, Any]]:
    models = []
    for p in MODELS_DIR.glob("*.joblib"):
        try:
            art = joblib.load(p)
            models.append({
                "model_id": art["model_id"],
                "created_at": art["created_at"],
                "dataset_name": art["dataset_name"],
                "target_col": art["target_col"],
                "problem_type": art["problem_type"],
                "champion_name": art["champion_name"],
                "primary_metric_name": art["champion_metrics"]["primary_metric_name"],
                "primary_metric_value": art["champion_metrics"]["primary_metric_value"]
            })
        except Exception:
            continue
    return sorted(models, key=lambda x: x["created_at"], reverse=True)

def predict_single(model_id: str, input_features: Dict[str, Any]) -> Dict[str, Any]:
    artifact = load_model_artifact(model_id)
    model = artifact["model"]
    preprocessor = artifact["preprocessor"]
    problem_type = artifact["problem_type"]
    
    # Preprocess the input
    X_vec = preprocessor.transform_single(input_features)
    
    raw_pred = model.predict(X_vec)[0]
    
    if "classification" in problem_type:
        class_label = preprocessor.classes_[int(raw_pred)] if preprocessor.classes_ else str(raw_pred)
        probabilities = {}
        confidence = 100.0
        
        if hasattr(model, "predict_proba"):
            probs = model.predict_proba(X_vec)[0]
            for cls_name, p in zip(preprocessor.classes_, probs):
                probabilities[cls_name] = round(float(p) * 100, 2)
            confidence = max(probabilities.values()) if probabilities else 100.0
            
        return {
            "prediction": class_label,
            "raw_value": int(raw_pred),
            "confidence_percent": confidence,
            "probabilities": probabilities,
            "problem_type": "classification"
        }
    else:
        # Regression
        return {
            "prediction": round(float(raw_pred), 2),
            "raw_value": float(raw_pred),
            "problem_type": "regression"
        }

def predict_batch(model_id: str, df: pd.DataFrame) -> pd.DataFrame:
    artifact = load_model_artifact(model_id)
    model = artifact["model"]
    preprocessor = artifact["preprocessor"]
    problem_type = artifact["problem_type"]
    
    X_mat, df_result = preprocessor.transform_batch(df)
    preds = model.predict(X_mat)
    
    if "classification" in problem_type:
        if preprocessor.classes_:
            decoded = [preprocessor.classes_[int(p)] for p in preds]
            df_result[f"Nova_Predicted_{artifact['target_col']}"] = decoded
        else:
            df_result[f"Nova_Predicted_{artifact['target_col']}"] = preds
            
        if hasattr(model, "predict_proba"):
            probs = model.predict_proba(X_mat)
            df_result["Nova_Confidence_%"] = [round(float(np.max(p)) * 100, 1) for p in probs]
    else:
        df_result[f"Nova_Predicted_{artifact['target_col']}"] = [round(float(p), 2) for p in preds]
        
    return df_result
