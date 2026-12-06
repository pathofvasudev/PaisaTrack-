
from fastapi import FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.core.database import engine

app = FastAPI(
    title="PaisaTrack API",
    description="Student Personal Finance Management API",
    version="0.1.0",
)


@app.get("/health", tags=["Health"])
async def health():
    return {
        "status": "healthy",
        "application": "PaisaTrack API",
        "version": "0.1.0",
    }


@app.get("/health/db", tags=["Health"])
async def database_health():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected",
        }

    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail="Database connection unavailable",
        )
