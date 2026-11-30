@echo off
title Fieldnote BMS Studio Launcher
echo [1/2] Backend (FastAPI) baslatiliyor...
start "BMS Backend" cmd /k "cd backend && ..\.venv\Scripts\python.exe -m uvicorn app.main:app --reload"

echo [2/2] Frontend (Vite) baslatiliyor...
start "BMS Frontend" cmd /k "npm run dev"

echo Sistem baslatildi! Tarayicinizda http://localhost:5173 adresini acabilirsiniz.
pause
