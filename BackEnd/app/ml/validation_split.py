
from pathlib import Path

import pandas as pd

from sklearn.model_selection import train_test_split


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

print("After removing duplicates:", df.shape)


# --------------------------------------------------
# 3. Separate features and target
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
# 4. Handle invalid WBC values
# --------------------------------------------------

X.loc[X["wbc"] < 0, "wbc"] = float("nan")


# --------------------------------------------------
# 5. First split: 70% training, 30% temporary
# --------------------------------------------------

X_train, X_temp, y_train, y_temp = train_test_split(
    X,
    y,
    test_size=0.30,
    random_state=42,
    stratify=y
)


# --------------------------------------------------
# 6. Second split: 15% validation, 15% testing
# --------------------------------------------------

X_validation, X_test, y_validation, y_test = train_test_split(
    X_temp,
    y_temp,
    test_size=0.50,
    random_state=42,
    stratify=y_temp
)


# --------------------------------------------------
# 7. Display dataset shapes
# --------------------------------------------------

print("\n========== DATASET SPLIT ==========")

print("Training features:", X_train.shape)
print("Validation features:", X_validation.shape)
print("Testing features:", X_test.shape)


# --------------------------------------------------
# 8. Display label distribution
# --------------------------------------------------

print("\n========== TRAINING LABELS ==========")
print(y_train.value_counts().sort_index())

print("\n========== VALIDATION LABELS ==========")
print(y_validation.value_counts().sort_index())

print("\n========== TESTING LABELS ==========")
print(y_test.value_counts().sort_index())


# --------------------------------------------------
# 9. Verify split percentages
# --------------------------------------------------

print("\n========== SPLIT PERCENTAGES ==========")

print("Training:", round(len(X_train) / len(df) * 100, 2), "%")
print("Validation:", round(len(X_validation) / len(df) * 100, 2), "%")
print("Testing:", round(len(X_test) / len(df) * 100, 2), "%")


# --------------------------------------------------
# 10. Verify no overlapping records
# --------------------------------------------------

train_ids = set(X_train.index)
validation_ids = set(X_validation.index)
test_ids = set(X_test.index)

print("\n========== OVERLAP VERIFICATION ==========")

print("Training vs Validation:", len(train_ids & validation_ids))
print("Training vs Testing:", len(train_ids & test_ids))
print("Validation vs Testing:", len(validation_ids & test_ids))

print("\nValidation split completed successfully!")
