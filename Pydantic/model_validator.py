# model_validator are used to perform validation with more that one field of model

from pydantic import BaseModel, model_validator, EmailStr
from typing import List,Dict


class Patient(BaseModel):
    name:str
    age: int
    email: EmailStr
    weight: float
    allergies : List[str]
    contact_details : Dict[str,str]

    # Example 1: Consider to validate in a way if age is greater than or equal to 60 so patiem shoul have emergency contact number in contact_details.
    
    @model_validator(mode='after') # after shows -> after type coercion 
    def validate_emergency_number(cls, model):
        if model.age>=60 and 'emergency' not in model.contact_details:
            raise ValueError("Patients older than age 60 should have emergency contact number")
  
def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.allergies)


patient_info = {
    "name": "John Doe",
    "age": 60,
    "email": "arham@meezan.com",
    "weight": 70.2,
    "allergies": ["penicillin", "aspirin"],
    "contact_details": {"email": "john.doe@example.com", "emergency": "1234567890"}
}

patient = Patient(**patient_info)

insert_patient_data(patient)
