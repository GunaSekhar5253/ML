
from pathlib import Path

import pandas as pd

from sklearn.impute import SimpleImputer
from sklearn.ensemble import IsolationForest
from sklearn.pipeline import Pipeline


# 1. Load dataset
project_root = Path(__file__).resolve().parents[2]

dataset_path = project_root / "dataset" / "laboratory_data.csv"

df = pd.read_csv(dataset_path)


# 2. Select features
features = [
    "hemoglobin",
    "wbc",
    "platelets",
    "glucose",
    "creatinine"
]

X = df[features].copy()


# 3. Handle invalid WBC values
X.loc[X["wbc"] < 0, "wbc"] = float("nan")


# 4. Test different contamination values
contamination_values = [0.01, 0.02, 0.05]

for contamination in contamination_values:

    pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),

        ("model", IsolationForest(
            n_estimators=100,
            contamination=contamination,
            random_state=42
        ))
    ])

    pipeline.fit(X)

    predictions = pipeline.predict(X)

    anomaly_count = (predictions == -1).sum()

    normal_count = (predictions == 1).sum()

    print(f"\nContamination: {contamination}")

    print("Normal records:", normal_count)

    print("Anomaly records:", anomaly_count)
