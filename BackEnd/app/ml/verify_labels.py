
from pathlib import Path
import pandas as pd

# Get project root directory
project_root = Path(__file__).resolve().parents[2]

# Load dataset
df = pd.read_csv(
    project_root / "dataset" / "laboratory_data.csv"
)

# Check labels before removing duplicates
print("Label distribution in original dataset:")
print(df["actual_anomaly"].value_counts())

# Remove duplicate patient records
df_unique = df.drop_duplicates(subset=["patient_id"])

print("\nDataset after removing duplicates:")
print("Total unique records:", len(df_unique))

print("\nLabel distribution after removing duplicates:")
print(df_unique["actual_anomaly"].value_counts())
