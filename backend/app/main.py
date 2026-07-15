from fastapi import FastAPI
from sqlalchemy import text

from app.api.auth import router as auth_router
from app.core.config import settings
from app.db.database import engine, create_tables

app = FastAPI(
    title=settings.PROJECT_NAME
)


@app.on_event("startup")
def startup():
    create_tables()


app.include_router(auth_router)


@app.get("/")
def root():
    return {
        "project": settings.PROJECT_NAME
    }


@app.get("/health")
def health():
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected"
        }

    except Exception as e:
        return {
            "status": "failed",
            "error": str(e)
        }