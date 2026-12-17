
from pathlib import Path

import pandas as pd

from sklearn.impute import SimpleImputer
from sklearn.ensemble import IsolationForest
from sklearn.pipeline import Pipeline

from sklearn.metrics import (
    confusion_matrix,
    classification_report,
    precision_score,
    recall_score,
    f1_score
)


# 1. Load dataset
project_root = Path(__file__).resolve().parents[2]

dataset_path = project_root / "dataset" / "laboratory_data.csv"

df = pd.read_csv(dataset_path)


# 2. Remove duplicate patient records
df = df.drop_duplicates(subset=["patient_id"]).copy()


# 3. Select features
features = [
    "hemoglobin",
    "wbc",
    "platelets",
    "glucose",
    "creatinine"
]

X = df[features].copy()

y_actual = df["actual_anomaly"]


# 4. Handle invalid WBC values
X.loc[X["wbc"] < 0, "wbc"] = float("nan")


# 5. Create model pipeline
pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),

    ("model", IsolationForest(
        n_estimators=200,
        contamination=0.05,
        random_state=42
    ))
])


# 6. Train model
pipeline.fit(X)


# 7. Predict anomalies
predictions = pipeline.predict(X)

# Convert:
# Isolation Forest: 1 = Normal, -1 = Anomaly
# Evaluation:       0 = Normal,  1 = Anomaly

y_pred = (predictions == -1).astype(int)


# 8. Confusion matrix
cm = confusion_matrix(y_actual, y_pred)

print("\nConfusion Matrix:")
print(cm)


# 9. Evaluation metrics
precision = precision_score(y_actual, y_pred)
recall = recall_score(y_actual, y_pred)
f1 = f1_score(y_actual, y_pred)

print("\nPrecision:", round(precision, 4))
print("Recall:", round(recall, 4))
print("F1 Score:", round(f1, 4))


# 10. Classification report
print("\nClassification Report:")
print(classification_report(y_actual, y_pred))



# 11. Identify incorrect predictions

df["predicted_anomaly"] = y_pred

# False positives: Normal records predicted as anomalies
false_positives = df[
    (df["actual_anomaly"] == 0) &
    (df["predicted_anomaly"] == 1)
]

# False negatives: Injected anomalies predicted as normal
false_negatives = df[
    (df["actual_anomaly"] == 1) &
    (df["predicted_anomaly"] == 0)
]

print("\nFalse Positive Records:")
print(
    false_positives[
        ["patient_id", "hemoglobin", "wbc",
         "platelets", "glucose", "creatinine"]
    ].head(10)
)

print("\nFalse Negative Records:")
print(
    false_negatives[
        ["patient_id", "hemoglobin", "wbc",
         "platelets", "glucose", "creatinine"]
    ]
)
