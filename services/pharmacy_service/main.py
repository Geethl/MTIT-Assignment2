from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Pharmacy API", description="Microservice for handling pharmacy inventory and prescriptions")

class PharmacyItem(BaseModel):
    name: str
    stock_quantity: int
    price: float

pharmacy_db = []
item_id_counter = 1

@app.get("/", summary="List all pharmacy items")
def get_all_items():
    return pharmacy_db

@app.get("/{item_id}", summary="Get item by ID")
def get_item(item_id: int):
    for i in pharmacy_db:
        if i["id"] == item_id:
            return i
    raise HTTPException(status_code=404, detail="Item not found")

@app.post("/", summary="Create a pharmacy item")
def create_item(item: PharmacyItem):
    global item_id_counter
    item_dict = item.model_dump()
    item_dict["id"] = item_id_counter
    pharmacy_db.append(item_dict)
    item_id_counter += 1
    return item_dict

@app.put("/{item_id}", summary="Update a pharmacy item")
def update_item(item_id: int, item: PharmacyItem):
    for idx, i in enumerate(pharmacy_db):
        if i["id"] == item_id:
            updated_i = item.model_dump()
            updated_i["id"] = item_id
            pharmacy_db[idx] = updated_i
            return updated_i
    raise HTTPException(status_code=404, detail="Item not found")

@app.delete("/{item_id}", summary="Delete a pharmacy item")
def delete_item(item_id: int):
    for idx, i in enumerate(pharmacy_db):
        if i["id"] == item_id:
            return pharmacy_db.pop(idx)
    raise HTTPException(status_code=404, detail="Item not found")
