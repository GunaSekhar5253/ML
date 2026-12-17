
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt


# 1. Load dataset
project_root = Path(__file__).resolve().parents[2]

file_path = project_root / "dataset" / "laboratory_data.csv"

df = pd.read_csv(file_path)

print("\n========== DATASET OVERVIEW ==========")

# 2. Check number of rows and columns
print("\nDataset Shape:")
print(df.shape)

# 3. Display first 5 records
print("\nFirst 5 Records:")
print(df.head())

# 4. Display last 5 records
print("\nLast 5 Records:")
print(df.tail())

# 5. Understand column names and data types
print("\nDataset Information:")
df.info()

# 6. Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# 7. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 8. Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())



# Select numerical laboratory columns
lab_columns = [
    "hemoglobin",
    "wbc",
    "platelets",
    "glucose",
    "creatinine"
]

# 1. Histogram analysis
for column in lab_columns:
    plt.figure(figsize=(8, 4))

    df[column].dropna().hist(bins=30)

    plt.title(f"Distribution of {column}")
    plt.xlabel(column)
    plt.ylabel("Frequency")

    plt.tight_layout()
    plt.show()


# 2. Boxplot analysis
for column in lab_columns:
    plt.figure(figsize=(8, 3))

    df.boxplot(column=column)

    plt.title(f"Outlier Analysis - {column}")
    plt.ylabel(column)

    plt.tight_layout()
    plt.show()




# 3. IQR outlier analysis

print("\n========== IQR OUTLIER ANALYSIS ==========")

for column in lab_columns:

    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - (1.5 * IQR)
    upper_limit = Q3 + (1.5 * IQR)

    outliers = df[
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    ]

    print(f"\nColumn: {column}")
    print(f"Q1: {Q1:.2f}")
    print(f"Q3: {Q3:.2f}")
    print(f"IQR: {IQR:.2f}")
    print(f"Lower Limit: {lower_limit:.2f}")
    print(f"Upper Limit: {upper_limit:.2f}")
    print(f"Outlier Count: {len(outliers)}")




# ==========================================
# BIVARIATE ANALYSIS
# ==========================================

print("\n========== BIVARIATE ANALYSIS ==========")

# 1. Age vs Creatinine
plt.figure(figsize=(8, 5))

plt.scatter(
    df["age"],
    df["creatinine"],
    alpha=0.5
)

plt.title("Age vs Creatinine")
plt.xlabel("Age")
plt.ylabel("Creatinine")

plt.tight_layout()
plt.show()


# 2. Age vs Glucose
plt.figure(figsize=(8, 5))

plt.scatter(
    df["age"],
    df["glucose"],
    alpha=0.5
)

plt.title("Age vs Glucose")
plt.xlabel("Age")
plt.ylabel("Glucose")

plt.tight_layout()
plt.show()


# 3. WBC vs Hemoglobin
plt.figure(figsize=(8, 5))

plt.scatter(
    df["wbc"],
    df["hemoglobin"],
    alpha=0.5
)

plt.title("WBC vs Hemoglobin")
plt.xlabel("WBC")
plt.ylabel("Hemoglobin")

plt.tight_layout()
plt.show()




# ==========================================
# CORRELATION ANALYSIS
# ==========================================

numeric_columns = [
    "age",
    "hemoglobin",
    "wbc",
    "platelets",
    "glucose",
    "creatinine"
]

correlation = df[numeric_columns].corr()

print("\nCorrelation Matrix:")
print(correlation)

# Visualize correlation
plt.figure(figsize=(10, 7))

plt.imshow(
    correlation,
    cmap="coolwarm",
    vmin=-1,
    vmax=1
)

plt.colorbar(label="Correlation")

plt.xticks(
    range(len(numeric_columns)),
    numeric_columns,
    rotation=45
)

plt.yticks(
    range(len(numeric_columns)),
    numeric_columns
)

plt.title("Laboratory Features Correlation Heatmap")

plt.tight_layout()
plt.show()


# MULTIVARIATE ANALYSIS

import seaborn as sns
import matplotlib.pyplot as plt

numeric_columns = [
    "age",
    "hemoglobin",
    "wbc",
    "platelets",
    "glucose",
    "creatinine"
]

sns.pairplot(df[numeric_columns].dropna())

plt.suptitle(
    "Multivariate Analysis - Laboratory Dataset",
    y=1.02
)

plt.show()