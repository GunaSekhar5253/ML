
from sqlalchemy import (
    Column, BigInteger, String, Numeric,
    DateTime, TIMESTAMP, ForeignKey, text
)
from sqlalchemy.orm import relationship

from app.database.connection import Base


class LaboratorySample(Base):
    __tablename__ = "laboratory_samples"

    id = Column(BigInteger, primary_key=True, autoincrement=True)

    patient_id = Column(
        BigInteger,
        ForeignKey("patients.id"),
        nullable=False
    )

    sample_code = Column(String(50), unique=True, nullable=False)

    hemoglobin = Column(Numeric(10, 2), nullable=False)
    wbc = Column(Numeric(12, 2), nullable=False)
    platelets = Column(Numeric(12, 2), nullable=False)
    glucose = Column(Numeric(10, 2), nullable=False)
    creatinine = Column(Numeric(10, 2), nullable=False)

    collected_at = Column(
        DateTime,
        server_default=text("CURRENT_TIMESTAMP")
    )

    created_at = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP")
    )

    patient = relationship(
        "Patient",
        back_populates="samples"
    )

    prediction = relationship(
        "MLPrediction",
        back_populates="sample"
    )
