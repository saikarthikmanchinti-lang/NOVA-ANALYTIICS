import pandas as pd
import numpy as np
from typing import Tuple, List, Dict, Any, Optional
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, RobustScaler, MinMaxScaler, OneHotEncoder, LabelEncoder
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

class DataPreprocessor:
    def __init__(self, target_col: str, problem_type: str, test_size: float = 0.2, random_state: int = 42, scaler_type: str = "standard"):
        self.target_col = target_col
        self.problem_type = problem_type
        self.test_size = test_size
        self.random_state = random_state
        self.scaler_type = scaler_type
        
        self.num_cols: List[str] = []
        self.cat_cols: List[str] = []
        self.dropped_cols: List[str] = []
        self.feature_cols: List[str] = []
        self.transformed_feature_names: List[str] = []
        
        self.transformer: Optional[ColumnTransformer] = None
        self.label_encoder: Optional[LabelEncoder] = None
        self.classes_: List[str] = []
        self.feature_metadata: Dict[str, Any] = {}

    def _select_scaler(self):
        if self.scaler_type == "minmax":
            return MinMaxScaler()
        elif self.scaler_type == "robust":
            return RobustScaler()
        return StandardScaler()

    def fit_transform(self, df: pd.DataFrame, selected_features: Optional[List[str]] = None) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, Dict[str, Any]]:
        # Drop rows where target is NaN
        clean_df = df.dropna(subset=[self.target_col]).copy()
        
        y_raw = clean_df[self.target_col]
        X_raw = clean_df.drop(columns=[self.target_col])
        
        # If user specified selected features, filter
        if selected_features:
            valid_selected = [c for c in selected_features if c in X_raw.columns]
            X_raw = X_raw[valid_selected]
        
        # Automatically detect column types
        num_candidates = []
        cat_candidates = []
        dropped = []
        
        for col in X_raw.columns:
            # Check if ID-like or useless
            lower_col = str(col).lower()
            if lower_col in ['id', 'uuid', 'index', 'unnamed: 0', 'row_id', 'customer_id', 'patient_id'] or (
                X_raw[col].nunique() == len(X_raw) and pd.api.types.is_object_dtype(X_raw[col])
            ):
                dropped.append(col)
                continue
                
            if pd.api.types.is_numeric_dtype(X_raw[col]):
                num_candidates.append(col)
                self.feature_metadata[col] = {
                    "type": "numeric",
                    "min": float(X_raw[col].min()) if not X_raw[col].empty else 0,
                    "max": float(X_raw[col].max()) if not X_raw[col].empty else 100,
                    "mean": float(X_raw[col].mean()) if not X_raw[col].empty else 50,
                    "median": float(X_raw[col].median()) if not X_raw[col].empty else 50,
                    "sample_values": [float(v) for v in X_raw[col].dropna().head(5).tolist()]
                }
            else:
                cat_candidates.append(col)
                unique_vals = [str(x) for x in X_raw[col].dropna().unique().tolist()]
                self.feature_metadata[col] = {
                    "type": "categorical",
                    "categories": unique_vals[:50],
                    "sample_values": unique_vals[:5]
                }
        
        self.num_cols = num_candidates
        self.cat_cols = cat_candidates
        self.dropped_cols = dropped
        self.feature_cols = self.num_cols + self.cat_cols
        
        X = X_raw[self.feature_cols].copy()
        
        # Build transformers
        transformers = []
        if self.num_cols:
            num_pipe = Pipeline([
                ('imputer', SimpleImputer(strategy='median')),
                ('scaler', self._select_scaler())
            ])
            transformers.append(('num', num_pipe, self.num_cols))
            
        if self.cat_cols:
            # Ensure categorical features are string type for consistent OneHotEncoding
            for col in self.cat_cols:
                X[col] = X[col].astype(str)
            cat_pipe = Pipeline([
                ('imputer', SimpleImputer(strategy='most_frequent')),
                ('ohe', OneHotEncoder(handle_unknown='ignore', sparse_output=False))
            ])
            transformers.append(('cat', cat_pipe, self.cat_cols))
            
        self.transformer = ColumnTransformer(transformers=transformers, remainder='drop')
        
        # Fit-transform X
        X_transformed = self.transformer.fit_transform(X)
        
        # Get feature names after transformation
        feature_names = []
        if self.num_cols:
            feature_names.extend(self.num_cols)
        if self.cat_cols:
            try:
                ohe = self.transformer.named_transformers_['cat'].named_steps['ohe']
                cat_feature_names = ohe.get_feature_names_out(self.cat_cols)
                feature_names.extend(list(cat_feature_names))
            except Exception:
                feature_names.extend([f"cat_{i}" for i in range(X_transformed.shape[1] - len(self.num_cols))])
        self.transformed_feature_names = feature_names
        
        # Process target
        if "classification" in self.problem_type:
            self.label_encoder = LabelEncoder()
            y_clean = self.label_encoder.fit_transform(y_raw.astype(str))
            self.classes_ = [str(c) for c in self.label_encoder.classes_]
            
            # Stratified split if possible
            class_counts = pd.Series(y_clean).value_counts()
            can_stratify = (class_counts >= 2).all()
            
            stratify_val = y_clean if can_stratify else None
            X_train, X_test, y_train, y_test = train_test_split(
                X_transformed, y_clean, test_size=self.test_size, random_state=self.random_state, stratify=stratify_val
            )
        else:
            y_clean = y_raw.values.astype(float)
            self.classes_ = []
            X_train, X_test, y_train, y_test = train_test_split(
                X_transformed, y_clean, test_size=self.test_size, random_state=self.random_state
            )
            
        preprocessing_summary = {
            "total_rows": len(clean_df),
            "train_rows": len(X_train),
            "test_rows": len(X_test),
            "numerical_features": self.num_cols,
            "categorical_features": self.cat_cols,
            "dropped_features": self.dropped_cols,
            "total_transformed_features": X_transformed.shape[1],
            "feature_names": self.transformed_feature_names,
            "classes": self.classes_,
            "feature_metadata": self.feature_metadata
        }
        
        return X_train, X_test, y_train, y_test, preprocessing_summary

    def transform_single(self, input_dict: Dict[str, Any]) -> np.ndarray:
        """Transforms a single row dictionary for live prediction."""
        df_single = pd.DataFrame([input_dict])
        for col in self.cat_cols:
            if col in df_single.columns:
                df_single[col] = df_single[col].astype(str)
        # Ensure all columns present
        for col in self.feature_cols:
            if col not in df_single.columns:
                df_single[col] = np.nan
        df_filtered = df_single[self.feature_cols]
        return self.transformer.transform(df_filtered)

    def transform_batch(self, df_batch: pd.DataFrame) -> Tuple[np.ndarray, pd.DataFrame]:
        """Transforms an uploaded batch dataframe for bulk prediction."""
        clean_batch = df_batch.copy()
        for col in self.cat_cols:
            if col in clean_batch.columns:
                clean_batch[col] = clean_batch[col].astype(str)
            else:
                clean_batch[col] = "missing"
        for col in self.num_cols:
            if col not in clean_batch.columns:
                clean_batch[col] = np.nan
                
        df_filtered = clean_batch[self.feature_cols]
        return self.transformer.transform(df_filtered), clean_batch
