import time
import uuid
import joblib
from pathlib import Path
from typing import Dict, Any, List, Optional
import numpy as np

# Regression models
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor, ExtraTreesRegressor
from sklearn.linear_model import Ridge, LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.neighbors import KNeighborsRegressor

# Classification models
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier, ExtraTreesClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier

from app.core.config import MODELS_DIR
from app.ml.evaluator import evaluate_regression, evaluate_classification
from app.ml.preprocessor import DataPreprocessor

REGRESSION_MODELS = {
    "random_forest": {"name": "Random Forest Regressor", "cls": RandomForestRegressor, "params": {"n_estimators": 100, "random_state": 42}},
    "gradient_boosting": {"name": "Gradient Boosting Regressor", "cls": GradientBoostingRegressor, "params": {"n_estimators": 100, "random_state": 42}},
    "extra_trees": {"name": "Extra Trees Regressor", "cls": ExtraTreesRegressor, "params": {"n_estimators": 100, "random_state": 42}},
    "ridge": {"name": "Ridge Regression", "cls": Ridge, "params": {"alpha": 1.0}},
    "linear_regression": {"name": "Linear Regression", "cls": LinearRegression, "params": {}},
    "decision_tree": {"name": "Decision Tree Regressor", "cls": DecisionTreeRegressor, "params": {"max_depth": 6, "random_state": 42}},
    "knn": {"name": "K-Nearest Neighbors Regressor", "cls": KNeighborsRegressor, "params": {"n_neighbors": 5}}
}

CLASSIFICATION_MODELS = {
    "random_forest": {"name": "Random Forest Classifier", "cls": RandomForestClassifier, "params": {"n_estimators": 100, "random_state": 42}},
    "gradient_boosting": {"name": "Gradient Boosting Classifier", "cls": GradientBoostingClassifier, "params": {"n_estimators": 100, "random_state": 42}},
    "extra_trees": {"name": "Extra Trees Classifier", "cls": ExtraTreesClassifier, "params": {"n_estimators": 100, "random_state": 42}},
    "logistic_regression": {"name": "Logistic Regression", "cls": LogisticRegression, "params": {"max_iter": 1000, "random_state": 42}},
    "decision_tree": {"name": "Decision Tree Classifier", "cls": DecisionTreeClassifier, "params": {"max_depth": 6, "random_state": 42}},
    "svc": {"name": "Support Vector Classifier (SVC)", "cls": SVC, "params": {"probability": True, "random_state": 42}},
    "knn": {"name": "K-Nearest Neighbors Classifier", "cls": KNeighborsClassifier, "params": {"n_neighbors": 5}}
}

class AutoMLTrainer:
    def __init__(self, preprocessor: DataPreprocessor, problem_type: str, dataset_name: str, target_col: str):
        self.preprocessor = preprocessor
        self.problem_type = problem_type
        self.dataset_name = dataset_name
        self.target_col = target_col
        self.is_regression = "regression" in problem_type

    def train_single_model(self, model_key: str, X_train: np.ndarray, y_train: np.ndarray, X_test: np.ndarray, y_test: np.ndarray) -> Dict[str, Any]:
        model_pool = REGRESSION_MODELS if self.is_regression else CLASSIFICATION_MODELS
        if model_key not in model_pool:
            raise ValueError(f"Unknown model key '{model_key}'. Available: {list(model_pool.keys())}")
            
        model_info = model_pool[model_key]
        model_inst = model_info["cls"](**model_info["params"])
        
        start_time = time.time()
        model_inst.fit(X_train, y_train)
        train_duration_ms = round((time.time() - start_time) * 1000, 2)
        
        if self.is_regression:
            eval_results = evaluate_regression(
                model_inst, X_test, y_test, self.preprocessor.transformed_feature_names
            )
        else:
            eval_results = evaluate_classification(
                model_inst, X_test, y_test, self.preprocessor.transformed_feature_names, self.preprocessor.classes_
            )
            
        return {
            "model_key": model_key,
            "model_name": model_info["name"],
            "train_duration_ms": train_duration_ms,
            "model_instance": model_inst,
            **eval_results
        }

    def run_automl(self, X_train: np.ndarray, y_train: np.ndarray, X_test: np.ndarray, y_test: np.ndarray, selected_model: Optional[str] = "all") -> Dict[str, Any]:
        model_pool = REGRESSION_MODELS if self.is_regression else CLASSIFICATION_MODELS
        keys_to_train = list(model_pool.keys()) if selected_model == "all" or not selected_model else [selected_model]
        
        leaderboard = []
        trained_instances = {}
        
        for key in keys_to_train:
            try:
                res = self.train_single_model(key, X_train, y_train, X_test, y_test)
                inst = res.pop("model_instance")
                trained_instances[key] = inst
                leaderboard.append(res)
            except Exception as e:
                print(f"Error training {key}: {str(e)}")
                
        if not leaderboard:
            raise RuntimeError("Failed to train any machine learning models.")
            
        # Sort leaderboard to find champion
        if self.is_regression:
            # Rank by R2 score (higher is better)
            leaderboard = sorted(leaderboard, key=lambda x: x["metrics"]["r2_score"], reverse=True)
        else:
            # Rank by accuracy / f1 weighted (higher is better)
            leaderboard = sorted(leaderboard, key=lambda x: (x["metrics"]["accuracy"], x["metrics"]["f1_weighted"]), reverse=True)
            
        champion_summary = leaderboard[0]
        champion_key = champion_summary["model_key"]
        champion_model = trained_instances[champion_key]
        
        # Generate session model ID
        model_id = f"nova_model_{uuid.uuid4().hex[:10]}"
        
        # Package and persist
        model_artifact = {
            "model_id": model_id,
            "created_at": time.strftime("%Y-%m-%d %H:%M:%S"),
            "dataset_name": self.dataset_name,
            "target_col": self.target_col,
            "problem_type": self.problem_type,
            "champion_key": champion_key,
            "champion_name": champion_summary["model_name"],
            "model": champion_model,
            "preprocessor": self.preprocessor,
            "leaderboard": leaderboard,
            "champion_metrics": champion_summary
        }
        
        save_path = MODELS_DIR / f"{model_id}.joblib"
        joblib.dump(model_artifact, save_path)
        
        return {
            "model_id": model_id,
            "problem_type": self.problem_type,
            "dataset_name": self.dataset_name,
            "target_col": self.target_col,
            "champion": champion_summary,
            "leaderboard": leaderboard,
            "num_models_trained": len(leaderboard)
        }
