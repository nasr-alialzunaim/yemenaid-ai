from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.app.api.case_routes import router as case_router
from backend.app.api.dashboard_routes import router as dashboard_router
from backend.app.api.duplicate_routes import router as duplicate_router
from backend.app.core.config import get_settings
from backend.app.db.database import Base, engine

settings = get_settings()

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.app_name,
    description="AI-assisted humanitarian case triage tool for Yemen.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(case_router)
app.include_router(duplicate_router)
app.include_router(dashboard_router)


@app.get("/")
def root():
    return {
        "name": settings.app_name,
        "status": "running",
        "docs": "/docs",
    }
