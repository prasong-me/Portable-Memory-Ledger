from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.database import Base, engine
from app import models  # noqa: F401
from app.routers import extensions, health, knowledge

app = FastAPI(title=settings.app_name, version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=settings.allowed_origins, allow_credentials=True, allow_methods=["GET", "POST"], allow_headers=["*"])

@app.on_event("startup")
def create_local_schema():
    # Development bootstrap only; production must use versioned migrations.
    if settings.environment == "development":
        Base.metadata.create_all(bind=engine)

app.include_router(health.router, prefix="/api/v1")
app.include_router(knowledge.router, prefix="/api/v1")
app.include_router(extensions.router, prefix="/api/v1")

@app.get("/")
def root():
    return {"service": settings.app_name, "docs": "/docs", "api": "/api/v1"}
