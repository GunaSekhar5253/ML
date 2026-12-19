
from sqlalchemy import Column, BigInteger, String, Integer, TIMESTAMP, func
from sqlalchemy.orm import relationship

from app.database.connection import Base


class Patient(Base):
    __tablename__ = "patients"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    patient_code = Column(String(50), unique=True, nullable=False)
    patient_name = Column(String(150), nullable=False)
    age = Column(Integer, nullable=True)
    gender = Column(String(20), nullable=True)
    created_at = Column(TIMESTAMP, server_default=func.current_timestamp())

    samples = relationship(
        "LaboratorySample",
        back_populates="patient"
    )
