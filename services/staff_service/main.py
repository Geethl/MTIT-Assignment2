from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Staff API", description="Microservice for handling staff members")

class Staff(BaseModel):
    name: str
    role: str
    department: str

staff_db = []
staff_id_counter = 1

@app.get("/", summary="List all staff members")
def get_all_staff():
    return staff_db

@app.get("/{staff_id}", summary="Get staff member by ID")
def get_staff(staff_id: int):
    for s in staff_db:
        if s["id"] == staff_id:
            return s
    raise HTTPException(status_code=404, detail="Staff not found")

@app.post("/", summary="Create a new staff member")
def create_staff(staff: Staff):
    global staff_id_counter
    staff_dict = staff.model_dump()
    staff_dict["id"] = staff_id_counter
    staff_db.append(staff_dict)
    staff_id_counter += 1
    return staff_dict

@app.put("/{staff_id}", summary="Update a staff member")
def update_staff(staff_id: int, staff: Staff):
    for i, s in enumerate(staff_db):
        if s["id"] == staff_id:
            updated_s = staff.model_dump()
            updated_s["id"] = staff_id
            staff_db[i] = updated_s
            return updated_s
    raise HTTPException(status_code=404, detail="Staff not found")

@app.delete("/{staff_id}", summary="Delete a staff member")
def delete_staff(staff_id: int):
    for i, s in enumerate(staff_db):
        if s["id"] == staff_id:
            return staff_db.pop(i)
    raise HTTPException(status_code=404, detail="Staff not found")
