"""Application configuration"""
import os
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Database
DATABASE_URL = f"sqlite:///{BASE_DIR}/intelliqa.db"

# Security
SECRET_KEY = "intelliqa-secret-key-change-in-production-2024"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# CORS
CORS_ORIGINS = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

# ML Models
ML_MODELS_DIR = BASE_DIR / "ml" / "saved_models"
ML_DATASETS_DIR = BASE_DIR / "ml" / "datasets"

# API Settings
API_V1_PREFIX = "/api"
PROJECT_NAME = "IntelliQA API"
VERSION = "1.0.0"
