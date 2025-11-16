from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import logging

from app.config import settings
from app.api.endpoints import agriculture, weather, diseases, geospatial, auth
from app.database.connection import engine, Base

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AgriData Insights API",
    description="Backend API for agricultural data visualization dashboard",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/v1", tags=["authentication"])
app.include_router(agriculture.router, prefix="/api/v1/agriculture", tags=["agriculture"])
app.include_router(weather.router, prefix="/api/v1/weather", tags=["weather"])
app.include_router(diseases.router, prefix="/api/v1/diseases", tags=["diseases"])
app.include_router(geospatial.router, prefix="/api/v1/geospatial", tags=["geospatial"])

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def root():
    return {
        "message": "AgriData Insights API",
        "version": "1.0.0",
        "developer": "Simon Vudiya Lirova",
        "project_code": "7282025-172757"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": "2023-11-01T10:00:00Z"}

@app.get("/api/version")
async def version():
    return {
        "version": "1.0.0",
        "api": "v1",
        "project": "AgriData Insights Dashboard"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG
    )