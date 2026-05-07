from fastapi import APIRouter
from app.api.v1.endpoints.DBtestapi import router as db_test_router

api_router = APIRouter()

api_router.include_router(db_test_router)