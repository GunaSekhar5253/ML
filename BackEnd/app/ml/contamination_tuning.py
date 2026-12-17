
from pathlib import Path

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.ensemble import IsolationForest
from sklearn.pipeline import Pipeline

from sklearn.metrics import (
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)


# --------------------------------------------------
# 1. Load dataset
# --------------------------------------------------

project_root = Path(__file__).resolve().parents[2]

dataset_path = project_root / "dataset" / "laboratory_data.csv"

df = pd.read_csv(dataset_path)

df = df.drop_duplicates(subset=["patient_id"])

print("Dataset shape:", df.shape)


# --------------------------------------------------
# 2. Select features and labels
# --------------------------------------------------

features = [
    "hemoglobin",
    "wbc",
    "platelets",
    "glucose",
    "creatinine"
]

X = df[features].copy()

y = df["actual_anomaly"].copy()


# --------------------------------------------------
# 3. Handle invalid WBC values
# --------------------------------------------------

X.loc[X["wbc"] < 0, "wbc"] = float("nan")


# --------------------------------------------------
# 4. Split into training, validation and testing
# --------------------------------------------------

X_train, X_temp, y_train, y_temp = train_test_split(
    X,
    y,
    test_size=0.30,
    random_state=42,
    stratify=y
)

X_validation, X_test, y_validation, y_test = train_test_split(
    X_temp,
    y_temp,
    test_size=0.50,
    random_state=42,
    stratify=y_temp
)


# --------------------------------------------------
# 5. Define contamination values
# --------------------------------------------------

contamination_values = [0.01, 0.02, 0.05, 0.10]

results = []


# --------------------------------------------------
# 6. Train and evaluate each configuration
# --------------------------------------------------

for contamination in contamination_values:

    print(f"\nTesting contamination: {contamination}")

    model_pipeline = Pipeline([
        (
            "imputer",
            SimpleImputer(strategy="median")
        ),
        (
            "model",
            IsolationForest(
                n_estimators=200,
                contamination=contamination,
                random_state=42
            )
        )
    ])

    # Train using training features only
    model_pipeline.fit(X_train)

    # Predict using validation features
    predictions = model_pipeline.predict(X_validation)

    # Convert -1 (anomaly) and 1 (normal)
    # into 1 (anomaly) and 0 (normal)
    y_pred = (predictions == -1).astype(int)

    # Calculate evaluation metrics
    precision = precision_score(
        y_validation,
        y_pred,
        zero_division=0
    )

    recall = recall_score(
        y_validation,
        y_pred,
        zero_division=0
    )

    f1 = f1_score(
        y_validation,
        y_pred,
        zero_division=0
    )

    cm = confusion_matrix(
        y_validation,
        y_pred,
        labels=[0, 1]
    )

    tn, fp, fn, tp = cm.ravel()

    results.append({
        "contamination": contamination,
        "predicted_anomalies": int(y_pred.sum()),
        "true_positives": int(tp),
        "false_positives": int(fp),
        "false_negatives": int(fn),
        "precision": precision,
        "recall": recall,
        "f1_score": f1
    })


# --------------------------------------------------
# 7. Display comparison
# --------------------------------------------------

results_df = pd.DataFrame(results)

print("\n========== VALIDATION RESULTS ==========")

print(
    results_df.to_string(
        index=False,
        float_format=lambda value: f"{value:.4f}"
    )
)


# --------------------------------------------------
# 8. Identify best F1 configuration
# --------------------------------------------------

best_result = results_df.loc[
    results_df["f1_score"].idxmax()
]

print("\n========== BEST CONFIGURATION ==========")

print("Contamination:", best_result["contamination"])
print("Precision:", round(best_result["precision"], 4))
print("Recall:", round(best_result["recall"], 4))
print("F1 Score:", round(best_result["f1_score"], 4))
