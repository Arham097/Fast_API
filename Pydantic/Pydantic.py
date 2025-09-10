# Pydantic is used for type validation and data validation
from pydantic import BaseModel, Field, EmailStr
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name: Annotated[str, Field(max_length=50, title="Name of the Patient", description="Give the name of the patient in less than 50 characters", examples=['Arham', 'Akhzer'])]
    age: int
    email: EmailStr
    weight: Annotated[float, Field(gt=0, strict=True)] # strict true restrict type coersion
    married: Annotated[bool, Field(default=False, description="Is the person married or not")]
    allergies: Optional[List[str]] = None
    contact_details: Dict[str,str]

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)

patient_info = {
    "name": "John Doe",
    "age": 20,
    "email": "arham@gmail.com",
    "weight": 70.2,
    "allergies": ["penicillin", "aspirin"],
    "contact_details": {"email": "john.doe@example.com", "phone": "1234567890"}
}

patient = Patient(**patient_info)

insert_patient_data(patient)