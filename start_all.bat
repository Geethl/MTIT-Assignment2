@echo off
echo =======================================================
echo Preparing to start Healthcare Clinic Microservices...
echo =======================================================

echo 0. Starting API Gateway Service (Port 8000)
start "API Gateway (8000)" cmd /k "call venv\Scripts\activate && cd gateway && uvicorn main:app --port 8000 --reload"

echo 1. Starting Patient Service (Port 8001)
start "Patient Service (8001)" cmd /k "call venv\Scripts\activate && cd services\patient_service && uvicorn main:app --port 8001 --reload"

echo 2. Starting Staff Service (Port 8002)
start "Staff Service (8002)" cmd /k "call venv\Scripts\activate && cd services\staff_service && uvicorn main:app --port 8002 --reload"

echo 3. Starting Appointment Service (Port 8003)
start "Appointment Service (8003)" cmd /k "call venv\Scripts\activate && cd services\appointment_service && uvicorn main:app --port 8003 --reload"

echo 4. Starting Medical Records Service (Port 8004)
start "Medical Records Service (8004)" cmd /k "call venv\Scripts\activate && cd services\medical_records_service && uvicorn main:app --port 8004 --reload"

echo 5. Starting Pharmacy Service (Port 8005)
start "Pharmacy Service (8005)" cmd /k "call venv\Scripts\activate && cd services\pharmacy_service && uvicorn main:app --port 8005 --reload"

echo 6. Starting Billing Service (Port 8006)
start "Billing Service (8006)" cmd /k "call venv\Scripts\activate && cd services\billing_service && uvicorn main:app --port 8006 --reload"

echo =======================================================
echo All services have been launched in separate windows!
echo Access the unified Gateway Swagger at: http://localhost:8000/docs
echo =======================================================
pause
