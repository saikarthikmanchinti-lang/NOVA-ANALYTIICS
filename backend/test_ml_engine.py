import os
import sys
import pandas as pd

# Add backend directory to sys.path
backend_dir = os.path.join(os.getcwd(), 'backend')
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)

from app.ml.detector import detect_problem_type
from app.ml.preprocessor import DataPreprocessor
from app.ml.trainer import AutoMLTrainer
from app.ml.pipeline import predict_single, predict_batch

print("--- 1. Testing Housing Regression ---")
df_house = pd.read_csv("backend/app/storage/sample_data/housing_regression.csv")
det_house = detect_problem_type(df_house, "Price_USD")
print("Detected:", det_house["display_type"], f"Confidence: {det_house['confidence']}%")
assert "regression" in det_house["problem_type"]

prep_house = DataPreprocessor("Price_USD", det_house["problem_type"])
X_train, X_test, y_train, y_test, summary = prep_house.fit_transform(df_house)
trainer_house = AutoMLTrainer(prep_house, det_house["problem_type"], "housing", "Price_USD")
res_house = trainer_house.run_automl(X_train, y_train, X_test, y_test, selected_model="all")
print("Champion Model:", res_house["champion"]["model_name"])
print("R2 Score:", res_house["champion"]["metrics"]["r2_score"])
print("MAE:", res_house["champion"]["metrics"]["mae"])
print("RMSE:", res_house["champion"]["metrics"]["rmse"])

# Test prediction
pred_house = predict_single(res_house["model_id"], {
    "SquareFeet": 2500, "Bedrooms": 3, "Bathrooms": 2.5, "Location": "Downtown",
    "Age_Years": 5, "GarageSpaces": 2, "DistanceToCity_KM": 4.5
})
print("Predicted House Price:", pred_house["prediction"])

print("\n--- 2. Testing Customer Churn Binary Classification ---")
df_churn = pd.read_csv("backend/app/storage/sample_data/customer_churn_classification.csv")
det_churn = detect_problem_type(df_churn, "Churn")
print("Detected:", det_churn["display_type"], f"Confidence: {det_churn['confidence']}%")
assert "classification" in det_churn["problem_type"]

prep_churn = DataPreprocessor("Churn", det_churn["problem_type"])
X_train_c, X_test_c, y_train_c, y_test_c, summary_c = prep_churn.fit_transform(df_churn)
trainer_churn = AutoMLTrainer(prep_churn, det_churn["problem_type"], "churn", "Churn")
res_churn = trainer_churn.run_automl(X_train_c, y_train_c, X_test_c, y_test_c, selected_model="all")
print("Champion Model:", res_churn["champion"]["model_name"])
print("Accuracy:", res_churn["champion"]["metrics"]["accuracy"], "%")
print("F1 Score:", res_churn["champion"]["metrics"]["f1_weighted"])

pred_churn = predict_single(res_churn["model_id"], {
    "Age": 45, "TenureMonths": 12, "Contract": "Month-to-Month", "MonthlyCharges": 95.0,
    "TotalCharges": 1140.0, "TechSupport": "No", "PaymentMethod": "Electronic Check", "SupportTickets": 3
})
print("Predicted Churn:", pred_churn["prediction"], "Confidence:", pred_churn["confidence_percent"], "%")

print("\nALL BACKEND ML TESTS PASSED SUCCESSFULLY!")
