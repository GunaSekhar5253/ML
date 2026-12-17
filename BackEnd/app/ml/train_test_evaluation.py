
from pathlib import Path

import pandas as pd

from sklearn.model_selection import train_test_split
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


# --------------------------------------------------
# 1. Load dataset
# --------------------------------------------------

project_root = Path(__file__).resolve().parents[2]

dataset_path = project_root / "dataset" / "laboratory_data.csv"

df = pd.read_csv(dataset_path)

print("Original dataset shape:", df.shape)


# --------------------------------------------------
# 2. Remove duplicate records
# --------------------------------------------------

df = df.drop_duplicates(subset=["patient_id"])

print("Dataset after removing duplicates:", df.shape)


# --------------------------------------------------
# 3. Select features and actual labels
# --------------------------------------------------

features = [
    "hemoglobin",
    "wbc",
    "platelets",
    "glucose",
    "creatinine"
]

X = df[features].copy()

y_actual = df["actual_anomaly"].copy()


# --------------------------------------------------
# 4. Handle invalid WBC values
# --------------------------------------------------

X.loc[X["wbc"] < 0, "wbc"] = float("nan")


# --------------------------------------------------
# 5. Split training and testing data
# --------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y_actual,
    test_size=0.20,
    random_state=42,
    stratify=y_actual
)


# --------------------------------------------------
# 6. Create ML pipeline
# --------------------------------------------------

model_pipeline = Pipeline([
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


# --------------------------------------------------
# 7. Train the model
# --------------------------------------------------

print("\nTraining Isolation Forest...")

# Isolation Forest is unsupervised.
# We train using X_train only.
model_pipeline.fit(X_train)

print("Model training completed!")


# --------------------------------------------------
# 8. Predict on unseen testing data
# --------------------------------------------------

predictions = model_pipeline.predict(X_test)

# Isolation Forest:
#  1  = Normal
# -1  = Anomaly
#
# Convert:
#  0  = Normal
#  1  = Anomaly

y_pred = (predictions == -1).astype(int)


# --------------------------------------------------
# 9. Evaluate model
# --------------------------------------------------

print("\n========== TEST DATA EVALUATION ==========")

print("Testing records:", len(X_test))

print("\nConfusion Matrix:")

cm = confusion_matrix(y_test, y_pred)

print(cm)


# --------------------------------------------------
# 10. Calculate evaluation metrics
# --------------------------------------------------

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

print("\nPrecision:", round(precision, 4))
print("Recall:", round(recall, 4))
print("F1 Score:", round(f1, 4))


# --------------------------------------------------
# 11. Classification report
# --------------------------------------------------

print("\nClassification Report:")

print(
    classification_report(
        y_test,
        y_pred,
        target_names=["Normal", "Anomaly"],
        zero_division=0
    )
)


# --------------------------------------------------
# 12. Display prediction distribution
# --------------------------------------------------

print("\n========== PREDICTION DISTRIBUTION ==========")

print(
    pd.Series(y_pred)
    .map({0: "Normal", 1: "Anomaly"})
    .value_counts()
)


# --------------------------------------------------
# 13. Identify false positives and false negatives
# --------------------------------------------------

results = X_test.copy()

results["patient_id"] = df.loc[X_test.index, "patient_id"]

results["actual_anomaly"] = y_test

results["predicted_anomaly"] = y_pred


false_positives = results[
    (results["actual_anomaly"] == 0) &
    (results["predicted_anomaly"] == 1)
]

false_negatives = results[
    (results["actual_anomaly"] == 1) &
    (results["predicted_anomaly"] == 0)
]


print("\n========== FALSE POSITIVES ==========")

print(false_positives)


print("\n========== FALSE NEGATIVES ==========")

print(false_negatives)
