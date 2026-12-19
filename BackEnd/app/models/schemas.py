
from pydantic import BaseModel, Field
from typing import Literal, Optional


class LaboratoryPredictionRequest(BaseModel):
    hemoglobin: float = Field(ge=0)
    wbc: float = Field(ge=0)
    platelets: float = Field(ge=0)
    glucose: float = Field(ge=0)
    creatinine: float = Field(ge=0)


class LaboratoryPredictionResponse(BaseModel):
    status: Literal["Normal", "Anomaly"]
    anomaly_score: float
    message: str


class PatientLaboratoryRequest(BaseModel):
    patient_code: str = Field(min_length=1, max_length=50)
    patient_name: str = Field(min_length=1, max_length=150)
    age: Optional[int] = Field(default=None, ge=0, le=120)
    gender: Optional[str] = Field(default=None, max_length=20)

    sample_code: str = Field(min_length=1, max_length=50)

    hemoglobin: float = Field(ge=0)
    wbc: float = Field(ge=0)
    platelets: float = Field(ge=0)
    glucose: float = Field(ge=0)
    creatinine: float = Field(ge=0)


class PatientLaboratoryResponse(BaseModel):
    patient_id: int
    patient_code: str
    patient_name: str

    sample_id: int
    sample_code: str

    prediction_id: int
    prediction_status: Literal["Normal", "Anomaly"]
    anomaly_score: float
    message: str

class LaboratoryHistoryResponse(BaseModel):
    patient_id: int
    patient_code: str
    patient_name: str
    age: Optional[int] = None
    gender: Optional[str] = None

    sample_id: int
    sample_code: str

    hemoglobin: float
    wbc: float
    platelets: float
    glucose: float
    creatinine: float

    prediction_id: int
    prediction_status: Literal["Normal", "Anomaly"]
    anomaly_score: float
    model_version: Optional[str] = None
