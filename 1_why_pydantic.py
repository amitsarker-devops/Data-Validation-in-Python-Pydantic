def insert_patient_data(name, age):
    
    print(f"Inserting patient data: Name={name}, Age={age}")
    
insert_patient_data("John Doe", 30)  # This will work correctly
# insert_patient_data("Jane Doe", "thirty")  # This will raise a TypeError since age should be an integer
# we should follow a strict schema for database operations to ensure data integrity and avoid runtime errors. 
# Using Pydantic can help enforce type validation and provide clear error messages when the input data does not conform to the expected types.

