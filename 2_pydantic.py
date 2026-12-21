from pydantic import BaseModel

class Patient(BaseModel):
    
    name: str
    age: int
    #weight: float
    
def insert_patient_data(patient: Patient):
    
    print(f"Inserting patient data: Name={patient.name}, Age={patient.age}")
    
    
def update_patient_data(patient: Patient):
    
    print(f"Updating patient data: Name={patient.name}, Age={patient.age}")


patient_info = {"name":"amit", "age": "30"} # pydantic smart enough to convert data type


parient1 = Patient(**patient_info)

insert_patient_data(parient1)
update_patient_data(parient1)