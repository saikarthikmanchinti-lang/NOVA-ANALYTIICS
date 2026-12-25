import os
import pandas as pd
import numpy as np

sample_dir = "backend/app/storage/sample_data"
os.makedirs(sample_dir, exist_ok=True)

# 1. Housing Valuation (Regression)
np.random.seed(42)
n = 350
sqft = np.random.randint(700, 4200, n)
beds = np.random.choice([1, 2, 3, 4, 5], n, p=[0.1, 0.25, 0.4, 0.15, 0.1])
baths = np.random.choice([1.0, 1.5, 2.0, 2.5, 3.0, 3.5], n)
loc = np.random.choice(['Downtown', 'Suburbs', 'Uptown', 'Waterfront', 'Countryside'], n)
age = np.random.randint(1, 45, n)
garage = np.random.choice([0, 1, 2, 3], n)
dist = np.random.uniform(1.0, 25.0, n).round(1)
price = (
    60000 
    + sqft * 195 
    + beds * 14000 
    + baths * 11000 
    - age * 750 
    + garage * 9500 
    - dist * 2200
    + np.where(loc == 'Waterfront', 135000, 0)
    + np.where(loc == 'Downtown', 75000, 0)
    + np.where(loc == 'Uptown', 45000, 0)
    + np.random.normal(0, 20000, n)
).round(-2)

df_housing = pd.DataFrame({
    'SquareFeet': sqft,
    'Bedrooms': beds,
    'Bathrooms': baths,
    'Location': loc,
    'Age_Years': age,
    'GarageSpaces': garage,
    'DistanceToCity_KM': dist,
    'Price_USD': price
})
df_housing.to_csv(f"{sample_dir}/housing_regression.csv", index=False)

# 2. Customer Churn (Binary Classification)
n = 400
age = np.random.randint(18, 70, n)
tenure = np.random.randint(1, 72, n)
contract = np.random.choice(['Month-to-Month', 'One-Year', 'Two-Year'], n, p=[0.5, 0.3, 0.2])
monthly = np.random.uniform(25.0, 120.0, n).round(2)
total = (monthly * tenure + np.random.normal(0, 15, n)).round(2)
support = np.random.choice(['Yes', 'No'], n, p=[0.45, 0.55])
payment = np.random.choice(['Electronic Check', 'Credit Card', 'Bank Transfer', 'Mailed Check'], n)
tickets = np.random.poisson(1.3, n)

logit = (
    -1.4 
    + (monthly / 100.0) * 1.7 
    - (tenure / 72.0) * 2.3 
    + (tickets * 0.55) 
    + np.where(contract == 'Month-to-Month', 1.1, -0.9)
    + np.where(support == 'No', 0.7, -0.4)
)
prob = 1 / (1 + np.exp(-logit))
churn = (np.random.uniform(0, 1, n) < prob).astype(int)

df_churn = pd.DataFrame({
    'Age': age,
    'TenureMonths': tenure,
    'Contract': contract,
    'MonthlyCharges': monthly,
    'TotalCharges': total,
    'TechSupport': support,
    'PaymentMethod': payment,
    'SupportTickets': tickets,
    'Churn': churn
})
df_churn.to_csv(f"{sample_dir}/customer_churn_classification.csv", index=False)

# 3. Customer Tier (Multiclass Classification)
n = 350
income = np.random.randint(20, 150, n)
spending = np.random.randint(1, 100, n)
frequency = np.random.randint(1, 40, n)
loyalty = np.random.randint(1, 8, n)

tier = []
for inc, sp in zip(income, spending):
    if inc > 90 and sp > 65:
        tier.append('Platinum')
    elif inc > 55 or sp > 50:
        tier.append('Gold')
    elif sp < 30:
        tier.append('Bronze')
    else:
        tier.append('Silver')

df_tier = pd.DataFrame({
    'AnnualIncome_k': income,
    'SpendingScore': spending,
    'PurchaseFrequency': frequency,
    'LoyaltyYears': loyalty,
    'CustomerTier': tier
})
df_tier.to_csv(f"{sample_dir}/customer_tier_multiclass.csv", index=False)

# 4. Medical / Heart Health (Classification)
n = 300
age = np.random.randint(28, 80, n)
sex = np.random.choice(['Male', 'Female'], n)
cholesterol = np.random.randint(140, 360, n)
blood_pressure = np.random.randint(95, 185, n)
max_heart_rate = np.random.randint(80, 205, n)
exercise_angina = np.random.choice(['Yes', 'No'], n, p=[0.35, 0.65])

risk_score = (
    (age - 50) * 0.04 
    + (cholesterol - 200) * 0.012 
    + (blood_pressure - 120) * 0.018 
    - (max_heart_rate - 140) * 0.015 
    + np.where(exercise_angina == 'Yes', 0.9, -0.3)
    + np.where(sex == 'Male', 0.4, 0.0)
)
risk_prob = 1 / (1 + np.exp(-risk_score))
target = (np.random.uniform(0, 1, n) < risk_prob).astype(int)

df_heart = pd.DataFrame({
    'Age': age,
    'Sex': sex,
    'Cholesterol': cholesterol,
    'RestingBP': blood_pressure,
    'MaxHeartRate': max_heart_rate,
    'ExerciseAngina': exercise_angina,
    'HeartDisease': target
})
df_heart.to_csv(f"{sample_dir}/heart_disease_classification.csv", index=False)

print("Generated all sample datasets in backend/app/storage/sample_data/")
