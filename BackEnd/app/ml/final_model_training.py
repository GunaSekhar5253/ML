
from pathlib import Path

import joblib
import pandas as pd

from sklearn.ensemble import IsolationForest
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    confusion_matrix,
    classification_report,
    precision_score,
    recall_score,
    f1_score
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline


# 1. Project paths
project_root = Path(__file__).resolve().parents[2]

dataset_path = project_root / "dataset" / "laboratory_data.csv"

model_dir = project_root / "saved_models"
model_dir.mkdir(parents=True, exist_ok=True)

model_path = model_dir / "final_isolation_forest.pkl"


# 2. Load dataset
df = pd.read_csv(dataset_path)

# Remove duplicate patients
df = df.drop_duplicates(subset=["patient_id"])

print("Dataset shape:", df.shape)


# 3. Select features and actual labels
features = [
    "hemoglobin",
    "wbc",
    "platelets",
    "glucose",
    "creatinine"
]

X = df[features].copy()
y = df["actual_anomaly"].copy()

# Replace invalid negative WBC values
X.loc[X["wbc"] < 0, "wbc"] = float("nan")


# 4. Split into training and temporary data
X_train, X_temp, y_train, y_temp = train_test_split(
    X,
    y,
    test_size=0.30,
    random_state=42,
    stratify=y
)

# 5. Split temporary data into validation and testing
X_validation, X_test, y_validation, y_test = train_test_split(
    X_temp,
    y_temp,
    test_size=0.50,
    random_state=42,
    stratify=y_temp
)

print("\nOriginal split:")
print("Training:", X_train.shape)
print("Validation:", X_validation.shape)
print("Testing:", X_test.shape)


# 6. Combine training and validation datasets
X_final_train = pd.concat(
    [X_train, X_validation],
    axis=0
)

y_final_train = pd.concat(
    [y_train, y_validation],
    axis=0
)

print("\nFinal training shape:", X_final_train.shape)
print("Final testing shape:", X_test.shape)


# 7. Create final ML pipeline
final_pipeline = Pipeline([
    (
        "imputer",
        SimpleImputer(strategy="median")
    ),
    (
        "model",
        IsolationForest(
            n_estimators=200,
            contamination=0.05,
            random_state=42
        )
    )
])


# 8. Train final model
final_pipeline.fit(X_final_train)

print("\nFinal model training completed!")


# 9. Save trained model
joblib.dump(final_pipeline, model_path)

print("Model saved at:", model_path)


# 10. Evaluate using untouched test data
predictions = final_pipeline.predict(X_test)

# Isolation Forest: -1 = anomaly, 1 = normal
y_pred = (predictions == -1).astype(int)


# 11. Evaluation metrics
cm = confusion_matrix(y_test, y_pred)

precision = precision_score(
    y_test,
    y_pred,
    zero_division=0
)

recall = recall_score(
    y_test,
    y_pred,
    zero_division=0
)

f1 = f1_score(
    y_test,
    y_pred,
    zero_division=0
)


print("\n========== FINAL TEST RESULTS ==========")

print("\nConfusion Matrix:")
print(cm)

print("\nPrecision:", round(precision, 4))
print("Recall:", round(recall, 4))
print("F1 Score:", round(f1, 4))

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        y_pred,
        target_names=["Normal", "Anomaly"],
        zero_division=0
    )
)


# 12. Prediction distribution
print("\nPrediction distribution:")
print(
    pd.Series(y_pred)
    .map({0: "Normal", 1: "Anomaly"})
    .value_counts()
)
