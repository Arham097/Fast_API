# computed_fields are used to include an extra field at run time used when calculate it through different fields

from pydantic import BaseModel, computed_field, field_validator, EmailStr
from typing import List,Dict


class Patient(BaseModel):
    name:str
    age: int
    email: EmailStr
    height: float # mtr
    weight: float # kg
    allergies : List[str]
    contact_details : Dict[str,str]

    # calculate bmi 
    @computed_field
    @property # shows a property will be add in model
    def bmi(self) -> float:
        bmi = round((self.weight/(self.height**2)),2)
        return bmi


def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.bmi)


patient_info = {
    "name": "John Doe",
    "age": 20,
    "email": "arham@meezan.com",
    "height": 50.2,
    "weight": 70.2,
    "allergies": ["penicillin", "aspirin"],
    "contact_details": {"email": "john.doe@example.com", "phone": "1234567890"}
}

patient = Patient(**patient_info)

insert_patient_data(patient)
