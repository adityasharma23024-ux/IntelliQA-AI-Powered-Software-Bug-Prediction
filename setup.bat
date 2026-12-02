@echo off
echo ===============================================
echo     INTELLIQA SETUP SCRIPT
echo ===============================================
echo.

REM Check Python
echo [1/6] Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from python.org
    pause
    exit /b 1
)
python --version
echo Python OK
echo.

REM Check Node.js
echo [2/6] Checking Node.js installation...
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Node.js is not installed or not in PATH
    echo Please install Node.js from nodejs.org
    pause
    exit /b 1
)
node --version
npm --version
echo Node.js and npm OK
echo.

REM Setup Backend
echo [3/6] Setting up Python virtual environment...
cd backend
if exist venv (
    echo Virtual environment already exists, skipping creation
) else (
    python -m venv venv
    echo Virtual environment created
)
echo.

echo [4/6] Installing Python dependencies...
call venv\Scripts\activate.bat
pip install --quiet fastapi uvicorn sqlalchemy pydantic scikit-learn pandas joblib python-multipart
echo Python dependencies installed
echo.

echo [5/6] Training ML models...
python train_models.py
echo.

REM Setup Frontend
echo [6/6] Installing frontend dependencies...
cd ..\frontend
call npm install
echo Frontend dependencies installed
echo.

cd ..
echo ===============================================
echo     SETUP COMPLETED SUCCESSFULLY!
echo ===============================================
echo.
echo To start IntelliQA, run: run_intelliqa.bat
echo.
pause
