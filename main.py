from fastapi import FastAPI, Path,Query
import json

from fastapi.exceptions import HTTPException

app = FastAPI()

def load_data():
    with open("patients.json", 'r') as f:
        data = json.load(f)
    return data

@app.get("/")
def hello():
    return {"message": "Hello World"}

@app.get("/about")
def about():
    return {"message": "About page"}

@app.get("/patients")
def get_patients():
    data = load_data()
    return data

@app.get("/patient/{patient_id}")
def view_patient(patient_id: str = Path(..., description="The ID of the patient", example = "P001")):
    data = load_data()

    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code = 404, detail = "Patient not found")

@app.get("/sort")
def sort_patients(sort_by: str = Query(...,description="Sort on the basis of height,weight, and bmi"), order: str = Query('asc', description="Sort in asc or desc order")):
    valid_fields = ['height', 'weight', 'bmi']
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f"Invalid sort field, shoulf be selected from {valid_fields}");
    if order not in ['asc', 'desc']:
        raise HTTPException(status_code=400, detail="Invalid order, should be either asc or desc")
    
    data = load_data()
    sort_order = True if order=='desc' else False
    sorted_data = sorted(data.values(), key=lambda x: x[sort_by], reverse=sort_order)
    return sorted_data
    