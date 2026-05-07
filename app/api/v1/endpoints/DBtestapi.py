from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.db.deps import get_db

router = APIRouter()

@router.get("/db-test")
async def db_test(db: Session = Depends(get_db)):
    result = await db.execute(text("SELECT 1"))
    return {"result": "ok"}
