
from pathlib import Path

import pandas as pd
import joblib

from sklearn.impute import SimpleImputer
from sklearn.ensemble import IsolationForest
from sklearn.pipeline import Pipeline


# 1. Project paths
project_root = Path(__file__).resolve().parents[2]

dataset_path = project_root / "dataset" / "laboratory_data.csv"

model_dir = project_root / "saved_models"
model_dir.mkdir(parents=True, exist_ok=True)


# 2. Load dataset
df = pd.read_csv(dataset_path)

print("Dataset shape:", df.shape)


# 3. Select numerical laboratory features
features = [
    "hemoglobin",
    "wbc",
    "platelets",
    "glucose",
    "creatinine"
]

X = df[features].copy()


# 4. Handle invalid WBC values
X.loc[X["wbc"] < 0, "wbc"] = float("nan")


# 5. Create ML pipeline
model_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("model", IsolationForest(
        n_estimators=100,
        contamination=0.05,
        random_state=42
    ))
])


# 6. Train the model
model_pipeline.fit(X)

print("Model training completed!")


# 7. Predict anomalies
predictions = model_pipeline.predict(X)

df["anomaly_status"] = predictions

df["anomaly_status"] = df["anomaly_status"].map({
    1: "Normal",
    -1: "Anomaly"
})


# 8. Display results
print("\nAnomaly distribution:")
print(df["anomaly_status"].value_counts())


# 9. Save trained model
model_path = model_dir / "isolation_forest.pkl"

joblib.dump(model_pipeline, model_path)

print("\nModel saved at:", model_path)


# 10. Inspect anomaly records

anomaly_records = df[df["anomaly_status"] == "Anomaly"]

print("\nFirst 10 anomaly records:")

print(
    anomaly_records[
        ["patient_id", "hemoglobin", "wbc",
         "platelets", "glucose", "creatinine"]
    ].head(10)
)



# 11. Calculate anomaly scores

anomaly_scores = model_pipeline.decision_function(X)

df["anomaly_score"] = anomaly_scores

# Display most unusual records
most_unusual = df.sort_values(
    by="anomaly_score",
    ascending=True
)

print("\nTop 10 most unusual records:")

print(
    most_unusual[
        ["patient_id", "anomaly_status", "anomaly_score",
         "hemoglobin", "wbc", "platelets",
         "glucose", "creatinine"]
    ].head(10)
)
