from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Appointment API", description="Microservice for handling appointments")

class Appointment(BaseModel):
    patient_id: int
    doctor_id: int
    date: str
    time: str
    reason: str

appointments_db = []
appointment_id_counter = 1

@app.get("/", summary="List all appointments")
def get_all_appointments():
    return appointments_db

@app.get("/{appointment_id}", summary="Get appointment by ID")
def get_appointment(appointment_id: int):
    for a in appointments_db:
        if a["id"] == appointment_id:
            return a
    raise HTTPException(status_code=404, detail="Appointment not found")

@app.post("/", summary="Create an appointment")
def create_appointment(appointment: Appointment):
    global appointment_id_counter
    app_dict = appointment.model_dump()
    app_dict["id"] = appointment_id_counter
    appointments_db.append(app_dict)
    appointment_id_counter += 1
    return app_dict

@app.put("/{appointment_id}", summary="Update an appointment")
def update_appointment(appointment_id: int, appointment: Appointment):
    for i, a in enumerate(appointments_db):
        if a["id"] == appointment_id:
            updated_a = appointment.model_dump()
            updated_a["id"] = appointment_id
            appointments_db[i] = updated_a
            return updated_a
    raise HTTPException(status_code=404, detail="Appointment not found")

@app.delete("/{appointment_id}", summary="Delete an appointment")
def delete_appointment(appointment_id: int):
    for i, a in enumerate(appointments_db):
        if a["id"] == appointment_id:
            return appointments_db.pop(i)
    raise HTTPException(status_code=404, detail="Appointment not found")
