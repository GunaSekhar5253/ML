
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.laboratory import router as laboratory_router


app = FastAPI(
    title="Laboratory Intelligence API",
    description="ML-powered laboratory anomaly detection",
    version="1.0.0"
)


# Enable CORS for Angular frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:4200",
        "http://127.0.0.1:4200"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Register API routes
app.include_router(laboratory_router)


@app.get("/")
def home():
    return {
        "message": "Laboratory Intelligence API is running"
    }
