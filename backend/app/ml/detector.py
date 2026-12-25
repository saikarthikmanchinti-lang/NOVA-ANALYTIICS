import pandas as pd
import numpy as np
from typing import Dict, Any, List

def detect_problem_type(df: pd.DataFrame, target_col: str) -> Dict[str, Any]:
    """
    Intelligent heuristic detection of ML problem type (Regression vs Classification)
    based on target column data type, cardinality, and statistical distribution.
    """
    if target_col not in df.columns:
        raise ValueError(f"Target column '{target_col}' not found in dataset.")
    
    series = df[target_col].dropna()
    total_samples = len(series)
    unique_vals = series.unique()
    unique_count = len(unique_vals)
    unique_ratio = unique_count / max(total_samples, 1)
    
    dtype = str(series.dtype)
    is_numeric = pd.api.types.is_numeric_dtype(series)
    is_bool = pd.api.types.is_bool_dtype(series) or series.isin([True, False, 'True', 'False', 0, 1]).all()
    is_object_or_cat = pd.api.types.is_object_dtype(series) or pd.api.types.is_categorical_dtype(series) or pd.api.types.is_string_dtype(series)

    reasons = []
    
    # 1. Direct Boolean or 2 unique values
    if unique_count == 2:
        problem_type = "binary_classification"
        display_type = "Binary Classification"
        confidence = 0.99
        reasons.append(f"Target contains exactly 2 distinct classes: {list(unique_vals)}.")
        reasons.append("Optimal for Logistic Regression, Random Forest Classifier, and Gradient Boosting.")
        classes = [str(x) for x in unique_vals]
        
    # 2. String/Categorical with <= 30 unique values
    elif is_object_or_cat or is_bool:
        if unique_count <= 50:
            problem_type = "multiclass_classification"
            display_type = "Multi-Class Classification"
            confidence = 0.96
            reasons.append(f"Target is categorical/text data with {unique_count} distinct categories.")
            reasons.append(f"Sample classes: {list(unique_vals[:5])}...")
            classes = [str(x) for x in unique_vals]
        else:
            # High cardinality categorical
            problem_type = "multiclass_classification"
            display_type = "High-Cardinality Classification"
            confidence = 0.80
            reasons.append(f"Target is categorical with high cardinality ({unique_count} unique labels).")
            classes = [str(x) for x in unique_vals[:30]]
            
    # 3. Numeric data
    elif is_numeric:
        # Check if integer with few unique values
        is_integer = pd.api.types.is_integer_dtype(series) or (series % 1 == 0).all()
        
        if is_integer and unique_count <= 10 and (unique_ratio < 0.05 or total_samples > 100):
            problem_type = "multiclass_classification"
            display_type = "Multi-Class Classification (Discrete)"
            confidence = 0.88
            reasons.append(f"Target consists of discrete integer labels with {unique_count} unique classes: {sorted(list(unique_vals))}.")
            reasons.append("Treated as categorical discrete target by default.")
            classes = [str(x) for x in sorted(list(unique_vals))]
        else:
            # Continuous numerical target
            problem_type = "regression"
            display_type = "Regression (Continuous Numerical)"
            confidence = 0.97
            reasons.append(f"Target is continuous numerical ({dtype}) with {unique_count} unique values across {total_samples} rows.")
            reasons.append(f"Target range: [{float(series.min()):.2f} to {float(series.max()):.2f}], Mean: {float(series.mean()):.2f}, Std: {float(series.std()):.2f}.")
            reasons.append("Optimal for predicting numerical values using R², MAE, RMSE metrics.")
            classes = []
    else:
        # Fallback
        problem_type = "regression" if unique_count > 20 else "multiclass_classification"
        display_type = "Regression" if problem_type == "regression" else "Multi-Class Classification"
        confidence = 0.70
        reasons.append(f"Heuristic fallback based on {unique_count} unique values.")
        classes = [str(x) for x in unique_vals[:20]]

    # Determine recommended metrics & algorithms
    if "classification" in problem_type:
        recommended_metrics = ["Accuracy", "F1-Score", "ROC-AUC", "Precision", "Recall", "Log Loss"]
        algorithms = [
            "Random Forest Classifier",
            "Gradient Boosting Classifier",
            "Logistic Regression",
            "Decision Tree Classifier",
            "Extra Trees Classifier",
            "K-Nearest Neighbors Classifier"
        ]
    else:
        recommended_metrics = ["R² Score", "MAE (Mean Absolute Error)", "RMSE (Root Mean Squared Error)", "MSE", "MAPE"]
        algorithms = [
            "Random Forest Regressor",
            "Gradient Boosting Regressor",
            "Ridge Regression",
            "Linear Regression",
            "Decision Tree Regressor",
            "Extra Trees Regressor",
            "K-Nearest Neighbors Regressor"
        ]

    # Target stats
    target_stats = {
        "count": total_samples,
        "missing_count": int(df[target_col].isna().sum()),
        "missing_percentage": round(float(df[target_col].isna().sum() / len(df) * 100), 2),
        "unique_count": unique_count,
        "dtype": dtype,
        "min": float(series.min()) if is_numeric else None,
        "max": float(series.max()) if is_numeric else None,
        "mean": float(series.mean()) if is_numeric else None,
        "median": float(series.median()) if is_numeric else None,
        "std": float(series.std()) if is_numeric else None,
        "value_counts": {str(k): int(v) for k, v in series.value_counts().head(10).items()}
    }

    return {
        "target_col": target_col,
        "problem_type": problem_type,
        "display_type": display_type,
        "confidence": round(confidence * 100, 1),
        "reasons": reasons,
        "classes": classes,
        "recommended_metrics": recommended_metrics,
        "recommended_algorithms": algorithms,
        "target_stats": target_stats
    }
