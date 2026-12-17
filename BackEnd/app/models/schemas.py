
from pydantic import BaseModel, Field


class LaboratoryPredictionRequest(BaseModel):
    hemoglobin: float = Field(ge=0)
    wbc: float = Field(ge=0)
    platelets: float = Field(ge=0)
    glucose: float = Field(ge=0)
    creatinine: float = Field(ge=0)


class LaboratoryPredictionResponse(BaseModel):
    status: str
    anomaly_score: float
    message: str
