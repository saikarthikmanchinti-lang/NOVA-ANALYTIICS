import urllib.request
import json
import pypdf

base_url = "http://127.0.0.1:8000/api"

print("==================================================")
print("NOVA ANALYTICS 2.0 — END-TO-END INTEGRATION TEST")
print("==================================================")

# 1. Test Auth
print("\n--- 1. Testing Authentication ---")
auth_payload = json.dumps({"username": "MANCHINTI SAI KARTHIK REDDY", "password": "password123"}).encode()
req = urllib.request.Request(f"{base_url}/auth/login", data=auth_payload, headers={"Content-Type": "application/json"})
with urllib.request.urlopen(req) as resp:
    auth_res = json.loads(resp.read().decode())
    print("Login Response:", auth_res["user"]["username"], "| Role:", auth_res["user"]["role"])
    token = auth_res["access_token"]

# 2. Test Dataset Load (Telecom Customer Churn)
print("\n--- 2. Testing Dataset Load (Telecom Customer Churn) ---")
req = urllib.request.Request(f"{base_url}/datasets/load-sample/customer_churn_classification", data=b"", headers={"Content-Type": "application/json"})
with urllib.request.urlopen(req) as resp:
    ds_res = json.loads(resp.read().decode())
    print(f"Dataset Loaded: {ds_res['name']} | ID: {ds_res['dataset_id']}")
    print(f"Rows: {ds_res['total_rows']}, Cols: {ds_res['total_cols']}, Missing: {ds_res['missing_percentage']}%")
    dataset_id = ds_res['dataset_id']

# 3. Test Problem Detection
print("\n--- 3. Testing Target Selection & Problem Detection ---")
detect_payload = json.dumps({"dataset_id": dataset_id, "target_col": "Churn"}).encode()
req = urllib.request.Request(f"{base_url}/automl/detect", data=detect_payload, headers={"Content-Type": "application/json"})
with urllib.request.urlopen(req) as resp:
    det_res = json.loads(resp.read().decode())
    print(f"Detected Type: {det_res['display_type']} | Confidence: {det_res['confidence']}%")
    print("Reasons:", det_res['reasons'])

# 4. Test AutoML Multi-Model Training
print("\n--- 4. Testing AutoML Multi-Model Training ---")
train_payload = json.dumps({
    "dataset_id": dataset_id,
    "target_col": "Churn",
    "problem_type": det_res['problem_type'],
    "selected_model": "all",
    "test_size": 0.2,
    "scaler_type": "standard"
}).encode()
req = urllib.request.Request(f"{base_url}/automl/train", data=train_payload, headers={"Content-Type": "application/json"})
with urllib.request.urlopen(req) as resp:
    train_res = json.loads(resp.read().decode())
    print(f"Model ID: {train_res['model_id']}")
    print(f"Champion Model: {train_res['champion']['model_name']}")
    print(f"Primary Metric ({train_res['champion']['primary_metric_name']}): {train_res['champion']['primary_metric_value']}%")
    print(f"Leaderboard ({len(train_res['leaderboard'])} algorithms tested):")
    for m in train_res['leaderboard']:
        print(f" - {m['model_name']}: {m['primary_metric_name']} = {m['primary_metric_value']}, Time = {m['train_duration_ms']}ms")
    model_id = train_res['model_id']

# 5. Test Live Single Prediction
print("\n--- 5. Testing Live Real-Time Prediction ---")
predict_payload = json.dumps({
    "model_id": model_id,
    "input_features": {
        "Age": 45,
        "TenureMonths": 12,
        "Contract": "Month-to-Month",
        "MonthlyCharges": 95.0,
        "TotalCharges": 1140.0,
        "TechSupport": "No",
        "PaymentMethod": "Electronic Check",
        "SupportTickets": 3
    }
}).encode()
req = urllib.request.Request(f"{base_url}/predict/single", data=predict_payload, headers={"Content-Type": "application/json"})
with urllib.request.urlopen(req) as resp:
    pred_res = json.loads(resp.read().decode())
    print("Prediction Output:", pred_res["prediction"])
    print("Confidence %:", pred_res["confidence_percent"])
    print("Probabilities:", pred_res.get("probabilities", {}))

# 6. Test Nova AI Copilot
print("\n--- 6. Testing Nova AI Copilot ---")
ai_payload = json.dumps({
    "query": "Why was this champion model selected and how does it perform?",
    "context": {
        "champion_name": train_res['champion']['model_name'],
        "primary_metric_name": train_res['champion']['primary_metric_name'],
        "primary_metric_value": train_res['champion']['primary_metric_value']
    }
}).encode()
req = urllib.request.Request(f"{base_url}/ai/chat", data=ai_payload, headers={"Content-Type": "application/json"})
with urllib.request.urlopen(req) as resp:
    ai_res = json.loads(resp.read().decode())
    print("Nova AI Reply:\n", ai_res["reply"])

# 7. Test PDF Report Verification
print("\n--- 7. Testing PDF Report Verification ---")
reader = pypdf.PdfReader('Nova_Analytics_2.0_AI_ML_Project_Report.pdf')
print("PDF Total Pages:", len(reader.pages))
assert len(reader.pages) == 20
assert "MANCHINTI SAI KARTHIK REDDY" in reader.pages[0].extract_text()
assert "NC.AI.U4AID25062" in reader.pages[0].extract_text()
print("PDF Verified: Exactly 20 Pages with verified student credentials!")

print("\n==================================================")
print("ALL HEALTH CHECKS & INTEGRATION TESTS PASSED 100%!")
print("==================================================")
