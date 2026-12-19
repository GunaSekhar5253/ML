
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.schemas import LaboratoryHistoryResponse
from app.services.history_service import get_laboratory_history

from app.database.connection import get_db
from app.models.schemas import (
    LaboratoryPredictionRequest,
    LaboratoryPredictionResponse,
    PatientLaboratoryRequest,
    PatientLaboratoryResponse
)
from app.services.prediction_service import predict_laboratory_result
from app.services.laboratory_service import analyze_and_save_laboratory

router = APIRouter(
    prefix="/api/laboratory",
    tags=["Laboratory"]
)


@router.post(
    "/predict",
    response_model=LaboratoryPredictionResponse
)
def predict_anomaly(request: LaboratoryPredictionRequest):
    try:
        result = predict_laboratory_result(
            request.model_dump()
        )

        message = (
            "Unusual laboratory pattern detected. Please review the result."
            if result["status"] == "Anomaly"
            else "No anomaly detected by the model."
        )

        return {
            "status": result["status"],
            "anomaly_score": result["anomaly_score"],
            "message": message
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(error)}"
        )


@router.post(
    "/analyze",
    response_model=PatientLaboratoryResponse
)
def analyze_laboratory(
    request: PatientLaboratoryRequest,
    db: Session = Depends(get_db)
):
    try:
        return analyze_and_save_laboratory(db, request)

    except ValueError as error:
        raise HTTPException(
            status_code=409,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to analyze and save laboratory records."
        )

@router.get(
    "/history",
    response_model=list[LaboratoryHistoryResponse]
)
def laboratory_history(
    db: Session = Depends(get_db)
):
    try:
        return get_laboratory_history(db)

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve laboratory history."
        )