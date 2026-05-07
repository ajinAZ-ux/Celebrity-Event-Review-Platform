from fastapi import FastAPI
from app.api.v1.api import api_router

app = FastAPI(title="High-Traffic Idol Schedule Service")

@app.on_event("startup")
async def startup_event():
    # Redis/Kafka 연결 로직 등
    pass

app.include_router(api_router, prefix="/api/v1")

@app.get("/health")
def health_check():
    return {"status": "ok"}
