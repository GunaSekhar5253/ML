
from fastapi import APIRouter, HTTPException

from app.models.schemas import (
    LaboratoryPredictionRequest,
    LaboratoryPredictionResponse
)

from app.services.prediction_service import (
    predict_laboratory_result
)


router = APIRouter(
    prefix="/api/laboratory",
    tags=["Laboratory"]
)


@router.post(
    "/predict",
    response_model=LaboratoryPredictionResponse
)
def predict_laboratory(
    request: LaboratoryPredictionRequest
):

    try:
        lab_data = request.model_dump()

        result = predict_laboratory_result(lab_data)

        if result["status"] == "Anomaly":
            message = (
                "Unusual laboratory pattern detected. "
                "Please review the result."
            )
        else:
            message = (
                "No anomaly detected by the model."
            )

        return {
            "status": result["status"],
            "anomaly_score": result["anomaly_score"],
            "message": message
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )
