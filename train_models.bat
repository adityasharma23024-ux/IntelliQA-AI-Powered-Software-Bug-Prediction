@echo off
title IntelliQA - Train ML Models
echo ===============================================
echo     TRAINING MACHINE LEARNING MODELS
echo ===============================================
echo.
cd backend
call venv\Scripts\activate.bat
python train_models.py
echo.
pause
