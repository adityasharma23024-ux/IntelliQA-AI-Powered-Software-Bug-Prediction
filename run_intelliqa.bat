@echo off
cls
echo ===============================================
echo     STARTING INTELLIQA APPLICATION
echo ===============================================
echo.
echo Backend will start on: http://127.0.0.1:8000
echo Frontend will start on: http://localhost:5173
echo API Docs available at: http://127.0.0.1:8000/docs
echo.
echo Press Ctrl+C in each window to stop the servers
echo.
pause
echo.
echo Starting Backend...
start cmd /k "cd /d %~dp0 && call start_backend.bat"
timeout /t 3 /nobreak >nul
echo.
echo Starting Frontend...
start cmd /k "cd /d %~dp0 && call start_frontend.bat"
echo.
echo ===============================================
echo     INTELLIQA IS STARTING...
echo ===============================================
echo.
echo Please wait for both servers to start.
echo The application will open automatically.
echo.
timeout /t 5 /nobreak >nul
start http://localhost:5173
echo.
echo Both servers are running!
echo Close this window anytime.
pause
