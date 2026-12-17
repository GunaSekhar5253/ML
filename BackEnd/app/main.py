
from fastapi import FastAPI

from app.routes.laboratory import router as laboratory_router


app = FastAPI(
    title="Laboratory Intelligence API",
    description="ML-powered laboratory anomaly detection",
    version="1.0.0"
)


app.include_router(laboratory_router)


@app.get("/")
def home():
    return {
        "message": "Laboratory Intelligence API is running"
    }
