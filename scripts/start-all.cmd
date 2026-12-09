@echo off
echo Starting ML Paradigms backend and frontend...
start "ML Paradigms - Backend" cmd /k "%~dp0start-backend.cmd"
timeout /t 2 /nobreak >nul
start "ML Paradigms - Frontend" cmd /k "%~dp0start-frontend.cmd"
echo.
echo Backend Swagger: http://127.0.0.1:8000/docs
echo Frontend:        http://127.0.0.1:5173
