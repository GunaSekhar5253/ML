
from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split


# --------------------------------------------------
# 1. Locate and load dataset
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
# 3. Separate input features (X) and target (y)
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

# Negative WBC values are invalid in our synthetic dataset.
# Replace them with NaN.
X.loc[X["wbc"] < 0, "wbc"] = float("nan")


# --------------------------------------------------
# 5. Split dataset into training and testing data
# --------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# --------------------------------------------------
# 6. Display dataset shapes
# --------------------------------------------------

print("\n========== DATASET SPLIT ==========")

print("Total records:", len(df))

print("\nTraining feature shape:", X_train.shape)
print("Testing feature shape:", X_test.shape)

print("\nTraining target shape:", y_train.shape)
print("Testing target shape:", y_test.shape)


# --------------------------------------------------
# 7. Display training label distribution
# --------------------------------------------------

print("\n========== TRAINING LABEL DISTRIBUTION ==========")

print(y_train.value_counts().sort_index())

print("\n========== TESTING LABEL DISTRIBUTION ==========")

print(y_test.value_counts().sort_index())


# --------------------------------------------------
# 8. Verify class percentages
# --------------------------------------------------

print("\n========== ANOMALY DISTRIBUTION ==========")

print(
    "Training anomaly percentage:",
    round(y_train.mean() * 100, 2),
    "%"
)

print(
    "Testing anomaly percentage:",
    round(y_test.mean() * 100, 2),
    "%"
)


# --------------------------------------------------
# 9. Verify no overlap between training and testing
# --------------------------------------------------

train_indices = set(X_train.index)
test_indices = set(X_test.index)

overlap = train_indices.intersection(test_indices)

print("\n========== SPLIT VERIFICATION ==========")

print("Overlapping records:", len(overlap))

if len(overlap) == 0:
    print("SUCCESS: Training and testing records are separate.")
else:
    print("ERROR: Overlapping records found!")
