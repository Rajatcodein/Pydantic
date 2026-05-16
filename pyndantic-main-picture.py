from pydantic import BaseModel,EmailStr,AnyUrl,Field
from typing import List,Dict,Optional
# TYPE VALIDATIONS-------
class Patient(BaseModel):
    name: str=Field(max_length=50)
    age:int=Field(gt=0,lt=90)
    # APPLYING DATA VALIDATION FOR SOME FIELD 
    email:EmailStr # validate correct format of email if email is not correct so it will give error
    linkedin:AnyUrl
    # ADD SOME FIELDS FOR PYDANTIC MODELS
    # APPLYING OPTIONAL TYPE 
    married:Optional[bool]=None
    weight:float = Field(gt=0)
    allergeis: List[str]
    contact_details:Dict[str,str]

def inserted_patient(patient:Patient):# Class vs. Instance: Patient (capital P) is the blueprint. patient (lowercase p) is the actual house you built. You can't see the color of the walls by looking at the blueprint; you have to look at the house.
    print(patient.name)
    print(patient.age)
    print(patient.allergeis)
    print(patient.contact_details)
    print(patient.married)
    print(patient.email)
    print(patient.linkedin)
    print(" inserted detail Successfully")
    print('\n')

def updated_patient(patient:Patient):
    print(patient.name)
    print(patient.age)
    print('optional wala bhi print hoga but default value jo set kiya gya hoga = ',patient.married)
    print(" updated detail Successfully")


Patient_info = {'name':'rajat','age': 25,'weight':45,'allergeis':['pollen','Dust'],'contact_details':{'ph_no':'932345'},'email':'rj@gmail.com','linkedin':'http://linkedin.com'} 

Patient1 = Patient(**Patient_info) # MAKE  OBJECT OF PATIENT CLASS AND UNPACK THE DICTIONARY USING ** 

#FUNCTION CALING
inserted_patient(Patient1) # PASS THE PATIENT OBJECT 

updated_patient(Patient1)