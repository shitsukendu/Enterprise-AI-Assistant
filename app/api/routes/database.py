from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.db.session import get_db

router = APIRouter(
    prefix="/api/v1",
    tags=["Database"]
)


@router.get("/db-check")
def database_check(db: Session = Depends(get_db)):

    result = db.execute(text("SELECT 1")).scalar_one()

    return {
        "status": "connected",
        "database": "PostgreSQL",
        "test_result": result
    }