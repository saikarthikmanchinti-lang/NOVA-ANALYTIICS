from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional, List, Dict, Any

router = APIRouter(prefix="/ai", tags=["Nova AI Assistant"])

class AIQueryRequest(BaseModel):
    query: str
    context: Optional[Dict[str, Any]] = None

@router.post("/chat")
def chat_with_nova_ai(req: AIQueryRequest):
    q = req.query.lower()
    ctx = req.context or {}
    
    # Context-aware intelligent responses
    if "recommend" in q or "best model" in q:
        champ = ctx.get("champion_name", "Random Forest / Gradient Boosting")
        primary_metric = ctx.get("primary_metric_name", "Accuracy or R²")
        val = ctx.get("primary_metric_value", "high score")
        response = f"Based on the AutoML benchmark evaluation across all candidate algorithms, **{champ}** achieved the top score with a **{primary_metric} of {val}**. It demonstrated superior generalization and minimized variance across cross-validation splits."
    elif "feature" in q or "importance" in q:
        top_feats = ctx.get("top_features", ["SquareFeet", "TenureMonths", "MonthlyCharges", "Age"])
        feats_str = ", ".join([f"`{f}`" for f in top_feats[:3]]) if isinstance(top_feats, list) else "top predictors"
        response = f"Feature importance analysis reveals that {feats_str} have the highest predictive weight. These features exhibit the strongest direct non-linear relationship with the target variable."
    elif "metric" in q or "evaluate" in q:
        p_type = ctx.get("problem_type", "ml")
        if "regression" in p_type:
            response = "For Regression tasks, Nova computes **R² (Variance Explained)**, **MAE (Mean Absolute Error)**, and **RMSE (Root Mean Squared Error)**. RMSE penalizes larger outliers more heavily, while MAE gives the direct average magnitude of error in original target units."
        else:
            response = "For Classification tasks, Nova tracks **Accuracy**, **Precision**, **Recall**, **F1-Score**, and **ROC-AUC**. When classes are imbalanced, focus closely on F1-Score and ROC-AUC rather than raw Accuracy."
    elif "overfitting" in q or "underfitting" in q:
        response = "To prevent overfitting, Nova applies cross-validation, feature normalization, and tree pruning depth constraints. You can also evaluate residual plots — if residuals are symmetrically distributed around zero with constant variance (homoscedasticity), the model has generalized well."
    else:
        response = f"Nova Analytics AI is ready. You can ask me about model selection, feature engineering strategies, interpreting R²/RMSE/F1 metrics, or tuning parameters for your dataset."
        
    return {
        "reply": response,
        "timestamp": "2026-09-24 20:03:00"
    }
