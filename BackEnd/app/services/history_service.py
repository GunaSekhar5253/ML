
from sqlalchemy.orm import Session

from app.models import Patient, LaboratorySample, MLPrediction


def get_laboratory_history(db: Session):

    records = (
        db.query(
            Patient.id.label("patient_id"),
            Patient.patient_code,
            Patient.patient_name,
            Patient.age,
            Patient.gender,

            LaboratorySample.id.label("sample_id"),
            LaboratorySample.sample_code,
            LaboratorySample.hemoglobin,
            LaboratorySample.wbc,
            LaboratorySample.platelets,
            LaboratorySample.glucose,
            LaboratorySample.creatinine,

            MLPrediction.id.label("prediction_id"),
            MLPrediction.prediction_status,
            MLPrediction.anomaly_score,
            MLPrediction.model_version
        )
        .join(
            LaboratorySample,
            Patient.id == LaboratorySample.patient_id
        )
        .join(
            MLPrediction,
            LaboratorySample.id == MLPrediction.sample_id
        )
        .order_by(
            MLPrediction.predicted_at.desc()
        )
        .all()
    )

    return [
        {
            "patient_id": row.patient_id,
            "patient_code": row.patient_code,
            "patient_name": row.patient_name,
            "age": row.age,
            "gender": row.gender,

            "sample_id": row.sample_id,
            "sample_code": row.sample_code,

            "hemoglobin": float(row.hemoglobin),
            "wbc": float(row.wbc),
            "platelets": float(row.platelets),
            "glucose": float(row.glucose),
            "creatinine": float(row.creatinine),

            "prediction_id": row.prediction_id,
            "prediction_status": row.prediction_status,
            "anomaly_score": float(row.anomaly_score),
            "model_version": row.model_version
        }
        for row in records
    ]
