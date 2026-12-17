
from pathlib import Path

import joblib
import pandas as pd


# 1. Locate the saved model
project_root = Path(__file__).resolve().parents[2]

model_path = (
    project_root
    / "saved_models"
    / "final_isolation_forest.pkl"
)


# 2. Load the trained pipeline
model = joblib.load(model_path)

print("Trained model loaded successfully!")


# 3. Create a new laboratory record
new_record = pd.DataFrame([
    {
        "hemoglobin": 13.5,
        "wbc": 35000,
        "platelets": 275000,
        "glucose": 105,
        "creatinine": 0.95
    }
])


# 4. Predict the record
prediction = model.predict(new_record)[0]


# 5. Get anomaly score
anomaly_score = model.decision_function(new_record)[0]


# 6. Convert prediction into readable output
if prediction == -1:
    status = "Anomaly"
else:
    status = "Normal"


# 7. Display result
print("\n========== PREDICTION RESULT ==========")

print("Laboratory Record:")
print(new_record.to_string(index=False))

print("\nPrediction:", status)
print("Anomaly Score:", round(anomaly_score, 5))
