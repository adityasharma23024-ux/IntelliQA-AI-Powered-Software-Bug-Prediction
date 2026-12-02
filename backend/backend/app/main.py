"""Main FastAPI application"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import CORS_ORIGINS, PROJECT_NAME, VERSION, API_V1_PREFIX
from app.database import Base, engine

# Import routes
from app.routes import bugs, ml, tests, analytics

# Create database tables
Base.metadata.create_all(bind=engine)

# Create FastAPI app
app = FastAPI(
    title=PROJECT_NAME,
    version=VERSION,
    description="AI-Powered Software Bug Prediction, Classification and Test Prioritization System"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to IntelliQA API",
        "version": VERSION,
        "docs": "/docs",
        "endpoints": {
            "bugs": f"{API_V1_PREFIX}/bugs",
            "ml_classification": f"{API_V1_PREFIX}/ml/classify",
            "ml_severity": f"{API_V1_PREFIX}/ml/predict-severity",
            "tests": f"{API_V1_PREFIX}/tests",
            "analytics": f"{API_V1_PREFIX}/analytics"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "IntelliQA API"}


# Include routers
app.include_router(bugs.router, prefix=f"{API_V1_PREFIX}/bugs", tags=["Bug Management - Module 2"])
app.include_router(ml.router, prefix=f"{API_V1_PREFIX}/ml", tags=["ML Classification & Severity - Modules 3 & 4"])
app.include_router(tests.router, prefix=f"{API_V1_PREFIX}/tests", tags=["Test Prioritization - Module 5"])
app.include_router(analytics.router, prefix=f"{API_V1_PREFIX}/analytics", tags=["Analytics"])


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
