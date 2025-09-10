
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


address_info = {"city": "Karachi", "state": "Sindh", "pin": "07511"}
address = Address(**address_info)

patient_info = {
    "name": "John Doe",
    "age": 20,
    "gender": "male",
    "address": address
}

patient = Patient(**patient_info)

temp = patient.model_dump() # convert Pydantic Object into Python Dictionaries
print(temp)
print(type(temp))


temp = patient.model_dump_json() # convert Pydantic Object into JSON
print(temp)
print(type(temp))