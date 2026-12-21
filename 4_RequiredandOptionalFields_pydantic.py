from pydantic import BaseModel
from typing import List, Dict, Optional

class Patient(BaseModel):
    
    name: str
    age: int
    weight: float
    married: bool = False
    allergies: Optional[List[str]] = None
    contact_details: Dict[str, str]
    
    
def insert_patient_data(patient: Patient):
    
    print(f"Inserting patient data: Name={patient.name}, Age={patient.age}")
    print(patient.allergies)
    print(patient.married)
        
    
def update_patient_data(patient: Patient):
    
    print(f"Updating patient data: Name={patient.name}, Age={patient.age}")


#patient_info = {"name":"amit", "age": "30", "weight": 100, "married": True, "allergies": ["fish", "cold", "dust"], "contact_details": {"email": "abc@gmail.com", "phone":"12342324"}}
patient_info = {"name":"amit", "age": "30", "weight": 100, "contact_details": {"email": "abc@gmail.com", "phone":"12342324"}}
parient1 = Patient(**patient_info)

insert_patient_data(parient1)
update_patient_data(parient1)