
from pathlib import Path

import pandas as pd
from sklearn.preprocessing import StandardScaler, MinMaxScaler

# 1. Load dataset
project_root = Path(__file__).resolve().parents[2]

file_path = (
    project_root / "dataset" / "laboratory_data.csv"
)

df = pd.read_csv(file_path)

# 2. Remove duplicate records
df = df.drop_duplicates().copy()

# 3. Handle invalid WBC values
df.loc[df["wbc"] < 0, "wbc"] = float("nan")

# 4. Select laboratory features
lab_columns = [
    "hemoglobin",
    "wbc",
    "platelets",
    "glucose",
    "creatinine"
]

# 5. Handle missing values
df[lab_columns] = df[lab_columns].fillna(
    df[lab_columns].median()
)

X = df[lab_columns]

# 6. StandardScaler
standard_scaler = StandardScaler()

X_standard = standard_scaler.fit_transform(X)

standard_df = pd.DataFrame(
    X_standard,
    columns=lab_columns
)

print("\nSTANDARD SCALER OUTPUT:")
print(standard_df.head())

print("\nStandardScaler means:")
print(standard_df.mean().round(4))

print("\nStandardScaler standard deviations:")
print(standard_df.std(ddof=0).round(4))

# 7. MinMaxScaler
minmax_scaler = MinMaxScaler()

X_minmax = minmax_scaler.fit_transform(X)

minmax_df = pd.DataFrame(
    X_minmax,
    columns=lab_columns
)

print("\nMINMAX SCALER OUTPUT:")
print(minmax_df.head())

print("\nMin values:")
print(minmax_df.min())

print("\nMax values:")
print(minmax_df.max())
