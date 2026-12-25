from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional, Dict, Any

from app.api.datasets import get_dataframe
from app.ml.detector import detect_problem_type
from app.ml.preprocessor import DataPreprocessor
from app.ml.trainer import AutoMLTrainer
from app.ml.pipeline import load_model_artifact, list_saved_models

router = APIRouter(prefix="/automl", tags=["AutoML Engine"])

class DetectRequest(BaseModel):
    dataset_id: str
    target_col: str

class TrainRequest(BaseModel):
    dataset_id: str
    target_col: str
    problem_type: Optional[str] = None
    selected_features: Optional[List[str]] = None
    selected_model: Optional[str] = "all"
    test_size: Optional[float] = 0.2
    scaler_type: Optional[str] = "standard"

@router.post("/detect")
def detect_target_problem_type(req: DetectRequest):
    df = get_dataframe(req.dataset_id)
    try:
        detection_result = detect_problem_type(df, req.target_col)
        return detection_result
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/train")
def train_automl_models(req: TrainRequest):
    df = get_dataframe(req.dataset_id)
    
    # 1. Detect or use user-selected problem type
    if not req.problem_type:
        detection = detect_problem_type(df, req.target_col)
        problem_type = detection["problem_type"]
    else:
        problem_type = req.problem_type
        
    # 2. Automated Preprocessing
    preprocessor = DataPreprocessor(
        target_col=req.target_col,
        problem_type=problem_type,
        test_size=req.test_size or 0.2,
        scaler_type=req.scaler_type or "standard"
    )
    
    try:
        X_train, X_test, y_train, y_test, prep_summary = preprocessor.fit_transform(
            df, selected_features=req.selected_features
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Preprocessing failed: {str(e)}")
        
    # 3. AutoML Model Training & Evaluation
    trainer = AutoMLTrainer(
        preprocessor=preprocessor,
        problem_type=problem_type,
        dataset_name=req.dataset_id,
        target_col=req.target_col
    )
    
    try:
        training_results = trainer.run_automl(
            X_train, y_train, X_test, y_test, selected_model=req.selected_model or "all"
        )
        return {
            **training_results,
            "preprocessing": prep_summary
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Model training failed: {str(e)}")

@router.get("/models")
def get_all_models():
    return {"models": list_saved_models()}

@router.get("/models/{model_id}")
def get_model_details(model_id: str):
    try:
        art = load_model_artifact(model_id)
        return {
            "model_id": art["model_id"],
            "created_at": art["created_at"],
            "dataset_name": art["dataset_name"],
            "target_col": art["target_col"],
            "problem_type": art["problem_type"],
            "champion_key": art["champion_key"],
            "champion_name": art["champion_name"],
            "champion": art["champion_metrics"],
            "leaderboard": art["leaderboard"],
            "feature_metadata": art["preprocessor"].feature_metadata,
            "feature_names": art["preprocessor"].transformed_feature_names,
            "classes": art["preprocessor"].classes_
        }
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))
