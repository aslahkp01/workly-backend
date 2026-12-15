from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from app.database import get_db
from app.exceptions import AppError


router = APIRouter(tags=["Health"])


@router.get("/")
def read_root():
    return {"message": "Welcome to workly"}


@router.get("/health")
def health_check():
    return {"status": "OK"}

@router.get("/ready")
def readiness_check(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
    except SQLAlchemyError:
        raise AppError(
            status_code=503,
            code="database_unavailable",
            detail="Database connection unavailable.",
        )
    return {"status": "ready"}