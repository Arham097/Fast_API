# field validator is used to perform complex data validations, and transformations
# here we take a usecase that an employee belong from hbl bank or mezan bank by comparing their emails

from pydantic import BaseModel, field_validator, EmailStr
from typing import List,Dict


class Patient(BaseModel):
    name:str
    age: int
    email: EmailStr
    weight: float
    allergies : List[str]
    contact_details : Dict[str,str]

    # complex data validations
    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
        valid_domains = ['hbl.com', 'meezan.com']
        domain = value.split('@')[-1]
        if domain not in valid_domains:
            raise ValueError("Not Valid Domain")
        return value
    
    # transformations
    @field_validator('name')
    @classmethod
    def name_upper(cls,value):
        return value.upper()

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.allergies)


patient_info = {
    "name": "John Doe",
    "age": 20,
    "email": "arham@meezan.com",
    "weight": 70.2,
    "allergies": ["penicillin", "aspirin"],
    "contact_details": {"email": "john.doe@example.com", "phone": "1234567890"}
}

patient = Patient(**patient_info)

insert_patient_data(patient)
