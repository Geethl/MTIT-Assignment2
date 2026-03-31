from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Billing API", description="Microservice for handling billing and payments")

class Bill(BaseModel):
    patient_id: int
    amount: float
    status: str
    date: str

billing_db = []
bill_id_counter = 1

@app.get("/", summary="List all bills")
def get_all_bills():
    return billing_db

@app.get("/{bill_id}", summary="Get bill by ID")
def get_bill(bill_id: int):
    for b in billing_db:
        if b["id"] == bill_id:
            return b
    raise HTTPException(status_code=404, detail="Bill not found")

@app.post("/", summary="Create a bill")
def create_bill(bill: Bill):
    global bill_id_counter
    bill_dict = bill.model_dump()
    bill_dict["id"] = bill_id_counter
    billing_db.append(bill_dict)
    bill_id_counter += 1
    return bill_dict

@app.put("/{bill_id}", summary="Update a bill")
def update_bill(bill_id: int, bill: Bill):
    for idx, b in enumerate(billing_db):
        if b["id"] == bill_id:
            updated_b = bill.model_dump()
            updated_b["id"] = bill_id
            billing_db[idx] = updated_b
            return updated_b
    raise HTTPException(status_code=404, detail="Bill not found")

@app.delete("/{bill_id}", summary="Delete a bill")
def delete_bill(bill_id: int):
    for idx, b in enumerate(billing_db):
        if b["id"] == bill_id:
            return billing_db.pop(idx)
    raise HTTPException(status_code=404, detail="Bill not found")
