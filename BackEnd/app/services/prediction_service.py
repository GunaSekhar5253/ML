
from pathlib import Path

import joblib
import pandas as pd


# Locate the project root
project_root = Path(__file__).resolve().parents[2]

model_path = (
    project_root
    / "saved_models"
    / "final_isolation_forest.pkl"
)


# Load model once when this module is imported
if not model_path.exists():
    raise FileNotFoundError(
        f"Trained model not found: {model_path}"
    )

model = joblib.load(model_path)


# Features expected by the trained model
FEATURES = [
    "hemoglobin",
    "wbc",
    "platelets",
    "glucose",
    "creatinine"
]


def predict_laboratory_result(lab_data: dict) -> dict:

    # Convert input into a DataFrame
    input_data = pd.DataFrame(
        [lab_data],
        columns=FEATURES
    )

    # Check for missing values
    if input_data.isnull().any().any():
        raise ValueError(
            "All laboratory values are required."
        )

    # Check for invalid negative values
    if (input_data < 0).any().any():
        raise ValueError(
            "Laboratory values cannot be negative."
        )

    # Predict
    prediction = model.predict(input_data)[0]

    # Calculate anomaly score
    anomaly_score = model.decision_function(
        input_data
    )[0]

    # Convert prediction
    status = (
        "Anomaly"
        if prediction == -1
        else "Normal"
    )

    return {
        "status": status,
        "anomaly_score": round(
            float(anomaly_score), 5
        )
    }
