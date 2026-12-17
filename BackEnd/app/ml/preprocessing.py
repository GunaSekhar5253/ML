
from pathlib import Path
import pandas as pd

# 1. Load dataset
project_root = Path(__file__).resolve().parents[2]

file_path = (
    project_root
    / "dataset"
    / "laboratory_data.csv"
)

df = pd.read_csv(file_path)

print("Original dataset shape:", df.shape)

# 2. Count duplicates
duplicate_count = df.duplicated().sum()

print("Duplicate records:", duplicate_count)

# 3. Remove duplicates
df_cleaned = df.drop_duplicates().copy()

print("After removing duplicates:", df_cleaned.shape)

# 4. Verify
print(
    "Remaining duplicates:",
    df_cleaned.duplicated().sum()
)



# STEP 2: INVALID VALUE ANALYSIS

lab_columns = [
    "hemoglobin",
    "wbc",
    "platelets",
    "glucose",
    "creatinine"
]

print("\n========== INVALID VALUE ANALYSIS ==========")

for column in lab_columns:

    negative_count = (df_cleaned[column] < 0).sum()

    print(f"\nColumn: {column}")
    print("Negative values:", negative_count)

    if negative_count > 0:
        print(
            df_cleaned.loc[
                df_cleaned[column] < 0,
                ["patient_id", column]
            ].head()
        )



# STEP 2B: HANDLE INVALID WBC VALUES

invalid_wbc_count = (
    df_cleaned["wbc"] < 0
).sum()

print("\nInvalid WBC values before cleaning:", invalid_wbc_count)

df_cleaned.loc[
    df_cleaned["wbc"] < 0,
    "wbc"
] = float("nan")

print(
    "Invalid WBC values after cleaning:",
    (df_cleaned["wbc"] < 0).sum()
)

print(
    "Missing WBC values after cleaning:",
    df_cleaned["wbc"].isnull().sum()
)



# STEP 3: MISSING VALUE ANALYSIS

lab_columns = [
    "hemoglobin",
    "wbc",
    "platelets",
    "glucose",
    "creatinine"
]

print("\n========== MISSING VALUE ANALYSIS ==========")

print("\nMissing values before imputation:")
print(df_cleaned[lab_columns].isnull().sum())

# Calculate median values
medians = df_cleaned[lab_columns].median()

print("\nMedian values:")
print(medians)

# Apply median imputation
df_cleaned[lab_columns] = (
    df_cleaned[lab_columns].fillna(medians)
)

print("\nMissing values after imputation:")
print(df_cleaned[lab_columns].isnull().sum())




# STEP 4: OUTLIER ANALYSIS USING IQR

lab_columns = [
    "hemoglobin",
    "wbc",
    "platelets",
    "glucose",
    "creatinine"
]

print("\n========== OUTLIER ANALYSIS ==========")

for column in lab_columns:

    Q1 = df_cleaned[column].quantile(0.25)
    Q3 = df_cleaned[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = df_cleaned[
        (df_cleaned[column] < lower_limit) |
        (df_cleaned[column] > upper_limit)
    ]

    print(f"\nColumn: {column}")
    print("Lower limit:", round(lower_limit, 2))
    print("Upper limit:", round(upper_limit, 2))
    print("Outlier count:", len(outliers))
