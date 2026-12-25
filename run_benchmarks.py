import sys, os, json
sys.path.insert(0, os.path.abspath('backend'))
import pandas as pd
from app.ml.detector import detect_problem_type
from app.ml.preprocessor import DataPreprocessor
from app.ml.trainer import AutoMLTrainer
from app.ml.pipeline import predict_single

datasets = [
    ('housing_regression.csv', 'Price_USD', 'California Housing Valuation'),
    ('customer_churn_classification.csv', 'Churn', 'Telecom Customer Churn'),
    ('customer_tier_multiclass.csv', 'CustomerTier', 'VIP Customer Loyalty Tier'),
    ('heart_disease_classification.csv', 'HeartDisease', 'Cardiovascular Health Risk')
]

for filename, target, name in datasets:
    path = os.path.join('backend/app/storage/sample_data', filename)
    df = pd.read_csv(path)
    det = detect_problem_type(df, target)
    prep = DataPreprocessor(target, det['problem_type'])
    X_train, X_test, y_train, y_test, summary = prep.fit_transform(df)
    trainer = AutoMLTrainer(prep, det['problem_type'], name, target)
    res = trainer.run_automl(X_train, y_train, X_test, y_test, selected_model='all')
    print('========================================')
    print(f"DATASET: {name} ({filename})")
    print(f"Rows: {len(df)}, Cols: {len(df.columns)}, Target: {target}, Problem: {det['problem_type']}")
    print(f"Champion: {res['champion']['model_name']} (Model ID: {res['model_id']})")
    print("Metrics:", json.dumps(res['champion']['metrics'], indent=2))
    print("Leaderboard:")
    for m in res['leaderboard']:
        print(f" - {m['model_name']}: {m['primary_metric_name']} = {m['primary_metric_value']}, Duration = {m['train_duration_ms']}ms")
