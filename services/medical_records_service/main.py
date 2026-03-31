from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Medical Records API", description="Microservice for handling medical records")

class MedicalRecord(BaseModel):
    patient_id: int
    doctor_id: int
    diagnosis: str
    treatment: str
    date: str

records_db = []
record_id_counter = 1

@app.get("/", summary="List all medical records")
def get_all_records():
    return records_db

@app.get("/{record_id}", summary="Get medical record by ID")
def get_record(record_id: int):
    for r in records_db:
        if r["id"] == record_id:
            return r
    raise HTTPException(status_code=404, detail="Medical Record not found")

@app.post("/", summary="Create a medical record")
def create_record(record: MedicalRecord):
    global record_id_counter
    record_dict = record.model_dump()
    record_dict["id"] = record_id_counter
    records_db.append(record_dict)
    record_id_counter += 1
    return record_dict

@app.put("/{record_id}", summary="Update a medical record")
def update_record(record_id: int, record: MedicalRecord):
    for i, r in enumerate(records_db):
        if r["id"] == record_id:
            updated_r = record.model_dump()
            updated_r["id"] = record_id
            records_db[i] = updated_r
            return updated_r
    raise HTTPException(status_code=404, detail="Medical Record not found")

@app.delete("/{record_id}", summary="Delete a medical record")
def delete_record(record_id: int):
    for i, r in enumerate(records_db):
        if r["id"] == record_id:
            return records_db.pop(i)
    raise HTTPException(status_code=404, detail="Medical Record not found")
