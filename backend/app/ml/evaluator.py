import numpy as np
import pandas as pd
from typing import Dict, Any, List, Optional
from sklearn.metrics import (
    r2_score, mean_absolute_error, mean_squared_error, mean_absolute_percentage_error,
    accuracy_score, precision_score, recall_score, f1_score, roc_auc_score,
    confusion_matrix, classification_report, roc_curve
)

def evaluate_regression(model: Any, X_test: np.ndarray, y_test: np.ndarray, feature_names: List[str]) -> Dict[str, Any]:
    y_pred = model.predict(X_test)
    
    r2 = float(r2_score(y_test, y_pred))
    mae = float(mean_absolute_error(y_test, y_pred))
    mse = float(mean_squared_error(y_test, y_pred))
    rmse = float(np.sqrt(mse))
    
    try:
        # Avoid division by zero in MAPE
        mask = y_test != 0
        if np.any(mask):
            mape = float(mean_absolute_percentage_error(y_test[mask], y_pred[mask]) * 100)
        else:
            mape = 0.0
    except Exception:
        mape = 0.0
        
    residuals = (y_test - y_pred).tolist()
    
    # Sample up to 150 points for responsive interactive plotting
    sample_indices = np.random.choice(len(y_test), min(len(y_test), 150), replace=False)
    
    actual_vs_predicted = [
        {"actual": round(float(y_test[i]), 2), "predicted": round(float(y_pred[i]), 2), "residual": round(float(residuals[i]), 2)}
        for i in sample_indices
    ]
    
    # Feature importances
    feature_importance = extract_feature_importance(model, feature_names)
    
    return {
        "metrics": {
            "r2_score": round(r2, 4),
            "mae": round(mae, 2),
            "rmse": round(rmse, 2),
            "mse": round(mse, 2),
            "mape": round(mape, 2)
        },
        "primary_metric_name": "R² Score",
        "primary_metric_value": round(r2, 4),
        "actual_vs_predicted": actual_vs_predicted,
        "residuals": [round(float(r), 2) for r in residuals[:150]],
        "feature_importance": feature_importance
    }

def evaluate_classification(model: Any, X_test: np.ndarray, y_test: np.ndarray, feature_names: List[str], class_names: List[str]) -> Dict[str, Any]:
    y_pred = model.predict(X_test)
    y_proba = None
    has_proba = hasattr(model, "predict_proba")
    
    if has_proba:
        try:
            y_proba = model.predict_proba(X_test)
        except Exception:
            y_proba = None

    accuracy = float(accuracy_score(y_test, y_pred))
    is_binary = len(class_names) == 2
    
    precision_macro = float(precision_score(y_test, y_pred, average='macro', zero_division=0))
    recall_macro = float(recall_score(y_test, y_pred, average='macro', zero_division=0))
    f1_macro = float(f1_score(y_test, y_pred, average='macro', zero_division=0))
    
    precision_weighted = float(precision_score(y_test, y_pred, average='weighted', zero_division=0))
    recall_weighted = float(recall_score(y_test, y_pred, average='weighted', zero_division=0))
    f1_weighted = float(f1_score(y_test, y_pred, average='weighted', zero_division=0))
    
    # ROC-AUC
    roc_auc = None
    roc_data = []
    if y_proba is not None:
        try:
            if is_binary:
                roc_auc = float(roc_auc_score(y_test, y_proba[:, 1]))
                fpr, tpr, _ = roc_curve(y_test, y_proba[:, 1])
                # Downsample ROC points for fast UI render
                step = max(1, len(fpr) // 30)
                roc_data = [{"fpr": round(float(f), 4), "tpr": round(float(t), 4)} for f, t in zip(fpr[::step], tpr[::step])]
            else:
                roc_auc = float(roc_auc_score(y_test, y_proba, multi_class='ovr'))
        except Exception:
            roc_auc = None
            
    # Confusion matrix
    cm = confusion_matrix(y_test, y_pred)
    cm_formatted = {
        "labels": class_names,
        "matrix": cm.tolist()
    }
    
    # Classification Report
    cr_dict = classification_report(y_test, y_pred, target_names=class_names, output_dict=True, zero_division=0)
    per_class_metrics = []
    for cls in class_names:
        if cls in cr_dict:
            per_class_metrics.append({
                "class": cls,
                "precision": round(float(cr_dict[cls]["precision"]), 3),
                "recall": round(float(cr_dict[cls]["recall"]), 3),
                "f1_score": round(float(cr_dict[cls]["f1-score"]), 3),
                "support": int(cr_dict[cls]["support"])
            })
            
    feature_importance = extract_feature_importance(model, feature_names)
    
    return {
        "metrics": {
            "accuracy": round(accuracy * 100, 2),
            "f1_macro": round(f1_macro, 4),
            "f1_weighted": round(f1_weighted, 4),
            "precision_macro": round(precision_macro, 4),
            "recall_macro": round(recall_macro, 4),
            "precision_weighted": round(precision_weighted, 4),
            "recall_weighted": round(recall_weighted, 4),
            "roc_auc": round(roc_auc, 4) if roc_auc is not None else None
        },
        "primary_metric_name": "Accuracy",
        "primary_metric_value": round(accuracy * 100, 2),
        "confusion_matrix": cm_formatted,
        "per_class_metrics": per_class_metrics,
        "roc_curve": roc_data,
        "feature_importance": feature_importance
    }

def extract_feature_importance(model: Any, feature_names: List[str]) -> List[Dict[str, Any]]:
    importances = []
    
    if hasattr(model, "feature_importances_"):
        raw_imp = model.feature_importances_
        for name, val in zip(feature_names, raw_imp):
            importances.append({"feature": name, "importance": round(float(val), 4)})
    elif hasattr(model, "coef_"):
        raw_coef = model.coef_
        if raw_coef.ndim > 1:
            mean_coef = np.mean(np.abs(raw_coef), axis=0)
        else:
            mean_coef = np.abs(raw_coef)
        for name, val in zip(feature_names, mean_coef):
            importances.append({"feature": name, "importance": round(float(val), 4)})
            
    # Sort descending and take top 15
    importances = sorted(importances, key=lambda x: x["importance"], reverse=True)[:15]
    
    # Normalize if possible
    total = sum(x["importance"] for x in importances)
    if total > 0:
        for item in importances:
            item["relative_percent"] = round((item["importance"] / total) * 100, 1)
    else:
        for item in importances:
            item["relative_percent"] = 0.0
            
    return importances
