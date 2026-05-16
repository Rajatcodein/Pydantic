from pydantic import BaseModel

class Address(BaseModel):

    city: str
    state: str
    pin: str

class Patient(BaseModel):

    name: str
    gender: str
    age: int
    address: Address

address_dict = {'city': 'bangaluru', 'state': 'karnatka', 'pin': '560061'}

address1 = Address(**address_dict)

patient_dict = {'name': 'Rajat', 'gender': 'male', 'age': 25, 'address': address1}

patient1 = Patient(**patient_dict)

print(patient1.address.city)
print(patient1.address.state)

temp = patient1.model_dump()

print(type(temp))























# Better organization of related data (e.g., vitals, address, insurance)

# Reusability: Use Vitals in multiple models (e.g., Patient, MedicalRecord)

# Readability: Easier for developers and API consumers to understand

# Validation: Nested models are validated automatically—no ex