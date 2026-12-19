
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.models import Patient, LaboratorySample, MLPrediction
from app.models.schemas import PatientLaboratoryRequest
from app.services.prediction_service import predict_laboratory_result


def analyze_and_save_laboratory(
    db: Session,
    request: PatientLaboratoryRequest
):
    try:
        # 1. Find existing patient or create a new patient
        patient = db.query(Patient).filter(
            Patient.patient_code == request.patient_code
        ).first()

        if patient:
            patient.patient_name = request.patient_name
            patient.age = request.age
            patient.gender = request.gender
        else:
            patient = Patient(
                patient_code=request.patient_code,
                patient_name=request.patient_name,
                age=request.age,
                gender=request.gender
            )

            db.add(patient)
            db.flush()

        # 2. Prepare laboratory values
        prediction_input = {
            "hemoglobin": request.hemoglobin,
            "wbc": request.wbc,
            "platelets": request.platelets,
            "glucose": request.glucose,
            "creatinine": request.creatinine
        }

        # 3. Run the existing ML prediction service
        prediction_result = predict_laboratory_result(prediction_input)

        # 4. Save laboratory sample
        sample = LaboratorySample(
            patient_id=patient.id,
            sample_code=request.sample_code,
            hemoglobin=request.hemoglobin,
            wbc=request.wbc,
            platelets=request.platelets,
            glucose=request.glucose,
            creatinine=request.creatinine
        )

        db.add(sample)
        db.flush()

        # 5. Save ML prediction
        prediction = MLPrediction(
            sample_id=sample.id,
            prediction_status=prediction_result["status"],
            anomaly_score=prediction_result["anomaly_score"],
            model_version="IsolationForest-v1"
        )

        db.add(prediction)

        # 6. Commit all three records together
        db.commit()

        # 7. Return saved result
        return {
            "patient_id": patient.id,
            "patient_code": patient.patient_code,
            "patient_name": patient.patient_name,
            "sample_id": sample.id,
            "sample_code": sample.sample_code,
            "prediction_id": prediction.id,
            "prediction_status": prediction_result["status"],
            "anomaly_score": prediction_result["anomaly_score"],
            "message": (
                "Unusual laboratory pattern detected. Please review the result."
                if prediction_result["status"] == "Anomaly"
                else "No anomaly detected by the model."
            )
        }

    except IntegrityError:
        db.rollback()
        raise ValueError(
            "Patient code or sample code already exists, or database constraints were violated."
        )

    except Exception:
        db.rollback()
        raise
