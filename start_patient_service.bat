@echo off
echo =======================================================
echo Preparing to start Patient Service...
echo =======================================================

echo Starting Patient Service (Port 8001)
start "Patient Service (8001)" cmd /k "call venv\Scripts\activate && cd services\patient_service && uvicorn main:app --port 8001 --reload"

echo =======================================================
echo Patient service has been launched in a separate window!
echo =======================================================
pause
