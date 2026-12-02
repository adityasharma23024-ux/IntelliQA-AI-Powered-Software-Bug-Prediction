@echo off
title IntelliQA Backend Server
echo Starting IntelliQA Backend Server...
echo.
cd backend
call venv\Scripts\activate.bat
set PYTHONPATH=.
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
