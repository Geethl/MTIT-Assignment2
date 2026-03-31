from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import httpx

app = FastAPI(title="API Gateway", version="1.0.0")
#nnnnn
# Microservice URLs
SERVICES = {
    "patients": "http://127.0.0.1:8001",
    "staff": "http://127.0.0.1:8002",
    "appointments": "http://127.0.0.1:8003",
    "medical_records": "http://127.0.0.1:8004",
    "pharmacy": "http://127.0.0.1:8005",
    "billing": "http://127.0.0.1:8006",
}

# Pydantic Models for Swagger UI
class Patient(BaseModel):
    name: str
    age: int
    contact: str

class Staff(BaseModel):
    name: str
    role: str
    department: str

class Appointment(BaseModel):
    patient_id: int
    doctor_id: int
    date: str
    time: str
    reason: str

class MedicalRecord(BaseModel):
    patient_id: int
    doctor_id: int
    diagnosis: str
    treatment: str
    date: str

class PharmacyItem(BaseModel):
    name: str
    stock_quantity: int
    price: float

class Bill(BaseModel):
    patient_id: int
    amount: float
    status: str
    date: str

# Helper Function
async def forward_request(method: str, url: str, data=None):
    async with httpx.AsyncClient() as client:
        try:
            if method == "GET":
                response = await client.get(url)
            elif method == "POST":
                response = await client.post(url, json=data)
            elif method == "PUT":
                response = await client.put(url, json=data)
            elif method == "DELETE":
                response = await client.delete(url)
            
            response.raise_for_status()
            return response.json()
        except httpx.HTTPStatusError as e:
            raise HTTPException(status_code=e.response.status_code, detail=e.response.json().get("detail", "Error"))
        except httpx.RequestError as e:
            raise HTTPException(status_code=503, detail="Service unavailable")

# PATIENTS
@app.get("/gateway/patients", tags=["Patients (Port 8001)"])
async def get_patients():
    return await forward_request("GET", f"{SERVICES['patients']}/")

@app.get("/gateway/patients/{patient_id}", tags=["Patients (Port 8001)"])
async def get_patient(patient_id: int):
    return await forward_request("GET", f"{SERVICES['patients']}/{patient_id}")

@app.post("/gateway/patients", tags=["Patients (Port 8001)"])
async def create_patient(patient: Patient):
    return await forward_request("POST", f"{SERVICES['patients']}/", data=patient.model_dump())

@app.put("/gateway/patients/{patient_id}", tags=["Patients (Port 8001)"])
async def update_patient(patient_id: int, patient: Patient):
    return await forward_request("PUT", f"{SERVICES['patients']}/{patient_id}", data=patient.model_dump())

@app.delete("/gateway/patients/{patient_id}", tags=["Patients (Port 8001)"])
async def delete_patient(patient_id: int):
    return await forward_request("DELETE", f"{SERVICES['patients']}/{patient_id}")

# STAFF
@app.get("/gateway/staff", tags=["Staff (Port 8002)"])
async def get_all_staff():
    return await forward_request("GET", f"{SERVICES['staff']}/")

@app.get("/gateway/staff/{staff_id}", tags=["Staff (Port 8002)"])
async def get_staff(staff_id: int):
    return await forward_request("GET", f"{SERVICES['staff']}/{staff_id}")

@app.post("/gateway/staff", tags=["Staff (Port 8002)"])
async def create_staff(staff: Staff):
    return await forward_request("POST", f"{SERVICES['staff']}/", data=staff.model_dump())

@app.put("/gateway/staff/{staff_id}", tags=["Staff (Port 8002)"])
async def update_staff(staff_id: int, staff: Staff):
    return await forward_request("PUT", f"{SERVICES['staff']}/{staff_id}", data=staff.model_dump())

@app.delete("/gateway/staff/{staff_id}", tags=["Staff (Port 8002)"])
async def delete_staff(staff_id: int):
    return await forward_request("DELETE", f"{SERVICES['staff']}/{staff_id}")

# APPOINTMENTS
@app.get("/gateway/appointments", tags=["Appointments (Port 8003)"])
async def get_all_appointments():
    return await forward_request("GET", f"{SERVICES['appointments']}/")

@app.get("/gateway/appointments/{appointment_id}", tags=["Appointments (Port 8003)"])
async def get_appointment(appointment_id: int):
    return await forward_request("GET", f"{SERVICES['appointments']}/{appointment_id}")

@app.post("/gateway/appointments", tags=["Appointments (Port 8003)"])
async def create_appointment(appointment: Appointment):
    return await forward_request("POST", f"{SERVICES['appointments']}/", data=appointment.model_dump())

@app.put("/gateway/appointments/{appointment_id}", tags=["Appointments (Port 8003)"])
async def update_appointment(appointment_id: int, appointment: Appointment):
    return await forward_request("PUT", f"{SERVICES['appointments']}/{appointment_id}", data=appointment.model_dump())

@app.delete("/gateway/appointments/{appointment_id}", tags=["Appointments (Port 8003)"])
async def delete_appointment(appointment_id: int):
    return await forward_request("DELETE", f"{SERVICES['appointments']}/{appointment_id}")

# MEDICAL RECORDS
@app.get("/gateway/medical-records", tags=["Medical Records (Port 8004)"])
async def get_all_records():
    return await forward_request("GET", f"{SERVICES['medical_records']}/")

@app.get("/gateway/medical-records/{record_id}", tags=["Medical Records (Port 8004)"])
async def get_record(record_id: int):
    return await forward_request("GET", f"{SERVICES['medical_records']}/{record_id}")

@app.post("/gateway/medical-records", tags=["Medical Records (Port 8004)"])
async def create_record(record: MedicalRecord):
    return await forward_request("POST", f"{SERVICES['medical_records']}/", data=record.model_dump())

@app.put("/gateway/medical-records/{record_id}", tags=["Medical Records (Port 8004)"])
async def update_record(record_id: int, record: MedicalRecord):
    return await forward_request("PUT", f"{SERVICES['medical_records']}/{record_id}", data=record.model_dump())

@app.delete("/gateway/medical-records/{record_id}", tags=["Medical Records (Port 8004)"])
async def delete_record(record_id: int):
    return await forward_request("DELETE", f"{SERVICES['medical_records']}/{record_id}")

# PHARMACY
@app.get("/gateway/pharmacy", tags=["Pharmacy (Port 8005)"])
async def get_all_items():
    return await forward_request("GET", f"{SERVICES['pharmacy']}/")

@app.get("/gateway/pharmacy/{item_id}", tags=["Pharmacy (Port 8005)"])
async def get_item(item_id: int):
    return await forward_request("GET", f"{SERVICES['pharmacy']}/{item_id}")

@app.post("/gateway/pharmacy", tags=["Pharmacy (Port 8005)"])
async def create_item(item: PharmacyItem):
    return await forward_request("POST", f"{SERVICES['pharmacy']}/", data=item.model_dump())

@app.put("/gateway/pharmacy/{item_id}", tags=["Pharmacy (Port 8005)"])
async def update_item(item_id: int, item: PharmacyItem):
    return await forward_request("PUT", f"{SERVICES['pharmacy']}/{item_id}", data=item.model_dump())

@app.delete("/gateway/pharmacy/{item_id}", tags=["Pharmacy (Port 8005)"])
async def delete_item(item_id: int):
    return await forward_request("DELETE", f"{SERVICES['pharmacy']}/{item_id}")

# BILLING
@app.get("/gateway/billing", tags=["Billing (Port 8006)"])
async def get_all_bills():
    return await forward_request("GET", f"{SERVICES['billing']}/")

@app.get("/gateway/billing/{bill_id}", tags=["Billing (Port 8006)"])
async def get_bill(bill_id: int):
    return await forward_request("GET", f"{SERVICES['billing']}/{bill_id}")

@app.post("/gateway/billing", tags=["Billing (Port 8006)"])
async def create_bill(bill: Bill):
    return await forward_request("POST", f"{SERVICES['billing']}/", data=bill.model_dump())

@app.put("/gateway/billing/{bill_id}", tags=["Billing (Port 8006)"])
async def update_bill(bill_id: int, bill: Bill):
    return await forward_request("PUT", f"{SERVICES['billing']}/{bill_id}", data=bill.model_dump())

@app.delete("/gateway/billing/{bill_id}", tags=["Billing (Port 8006)"])
async def delete_bill(bill_id: int):
    return await forward_request("DELETE", f"{SERVICES['billing']}/{bill_id}")
