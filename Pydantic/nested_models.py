
from pydantic import BaseModel, field_validator, EmailStr
from typing import List,Dict


class Address(BaseModel):
    city: str
    state: str
    pin: str

class Patient(BaseModel):
    name:str
    age: int
    gender: str
    address: Address

def insert_patient_data(patient: Patient):
    print(patient)

address_info = {"city": "Karachi", "state": "Sindh", "pin": "07511"}
address = Address(**address_info)

patient_info = {
    "name": "John Doe",
    "age": 20,
    "gender": "male",
    "address": address
}

patient = Patient(**patient_info)

insert_patient_data(patient)
