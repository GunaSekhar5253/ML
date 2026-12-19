
from sqlalchemy import (
    Column, BigInteger, String, Numeric,
    Enum, TIMESTAMP, ForeignKey, text
)
from sqlalchemy.orm import relationship

from app.database.connection import Base


class MLPrediction(Base):
    __tablename__ = "ml_predictions"

    id = Column(BigInteger, primary_key=True, autoincrement=True)

    sample_id = Column(
        BigInteger,
        ForeignKey("laboratory_samples.id"),
        nullable=False
    )

    prediction_status = Column(
        Enum("Normal", "Anomaly"),
        nullable=False
    )

    anomaly_score = Column(Numeric(12, 8), nullable=False)

    model_version = Column(String(100), nullable=True)

    predicted_at = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP")
    )

    sample = relationship(
        "LaboratorySample",
        back_populates="prediction"
    )
