
from pathlib import Path

import numpy as np
import pandas as pd


# 1. Configuration
TOTAL_RECORDS = 5000
RANDOM_STATE = 42

rng = np.random.default_rng(RANDOM_STATE)


# 2. Generate patient information
patient_ids = [
    f"PAT-{i:05d}" for i in range(1, TOTAL_RECORDS + 1)
]

ages = rng.integers(18, 85, size=TOTAL_RECORDS)

genders = rng.choice(
    ["Male", "Female"],
    size=TOTAL_RECORDS
)


# 3. Generate laboratory measurements
hemoglobin = rng.normal(13.5, 1.8, TOTAL_RECORDS)

wbc = rng.normal(7500, 2200, TOTAL_RECORDS)

platelets = rng.normal(275000, 65000, TOTAL_RECORDS)

glucose = rng.normal(105, 25, TOTAL_RECORDS)

creatinine = rng.normal(0.95, 0.25, TOTAL_RECORDS)


# 4. Create the DataFrame
data = pd.DataFrame({
    "patient_id": patient_ids,
    "age": ages,
    "gender": genders,
    "hemoglobin": np.round(hemoglobin, 2),
    "wbc": np.round(wbc, 2),
    "platelets": np.round(platelets, 2),
    "glucose": np.round(glucose, 2),
    "creatinine": np.round(creatinine, 2),
    "result_date": pd.date_range(
        start="2025-01-01",
        periods=TOTAL_RECORDS,
        freq="h"
    )
})


# 5. Introduce unusual measurements
anomaly_indices = rng.choice(
    TOTAL_RECORDS,
    size=75,
    replace=False
)

# Create ground-truth labels
data["actual_anomaly"] = 0

data.loc[anomaly_indices, "actual_anomaly"] = 1

data.loc[anomaly_indices[:25], "wbc"] *= 4

data.loc[anomaly_indices[25:50], "glucose"] *= 3

data.loc[anomaly_indices[50:], "platelets"] *= 0.1


# 6. Introduce missing values
lab_columns = [
    "hemoglobin",
    "wbc",
    "platelets",
    "glucose",
    "creatinine"
]

for column in lab_columns:
    missing_indices = rng.choice(
        TOTAL_RECORDS,
        size=int(TOTAL_RECORDS * 0.015),
        replace=False
    )

    data.loc[missing_indices, column] = np.nan


# 7. Introduce duplicate records
duplicate_records = data.sample(
    n=20,
    random_state=RANDOM_STATE
)

data = pd.concat(
    [data, duplicate_records],
    ignore_index=True
)


# 8. Save the dataset
project_root = Path(__file__).resolve().parents[2]

dataset_directory = project_root / "dataset"

dataset_directory.mkdir(
    parents=True,
    exist_ok=True
)

file_path = dataset_directory / "laboratory_data.csv"

data.to_csv(file_path, index=False)


# 9. Display dataset information
print("Laboratory dataset generated successfully!")
print(f"Total records: {len(data)}")
print(f"Total columns: {len(data.columns)}")
print(f"Saved location: {file_path}")

print("\nFirst 5 records:")
print(data.head())

print("\nDataset shape:")
print(data.shape)

print("\nMissing values:")
print(data.isnull().sum())

print("\nDuplicate records:")
print(data.duplicated().sum())
