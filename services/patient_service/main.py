from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Patient API", description="Microservice for handling patients")

class Patient(BaseModel):
    name: str
    age: int
    contact: str

patients_db = []
patient_id_counter = 1

@app.get("/", summary="List all patients")
def get_all_patients():
    return patients_db

@app.get("/{patient_id}", summary="Get patient by ID")
def get_patient(patient_id: int):
    for p in patients_db:
        if p["id"] == patient_id:
            return p
    raise HTTPException(status_code=404, detail="Patient not found")

@app.post("/", summary="Create a new patient")
def create_patient(patient: Patient):
    global patient_id_counter
    patient_dict = patient.model_dump()
    patient_dict["id"] = patient_id_counter
    patients_db.append(patient_dict)
    patient_id_counter += 1
    return patient_dict

@app.put("/{patient_id}", summary="Update an existing patient")
def update_patient(patient_id: int, patient: Patient):
    for i, p in enumerate(patients_db):
        if p["id"] == patient_id:
            updated_p = patient.model_dump()
            updated_p["id"] = patient_id
            patients_db[i] = updated_p
            return updated_p
    raise HTTPException(status_code=404, detail="Patient not found")

@app.delete("/{patient_id}", summary="Delete a patient")
def delete_patient(patient_id: int):
    for i, p in enumerate(patients_db):
        if p["id"] == patient_id:
            return patients_db.pop(i)
    raise HTTPException(status_code=404, detail="Patient not found")
