def insert_patient_data(name, age):
    
    print(f"Inserting patient data: Name={name}, Age={age}")
    
insert_patient_data("John Doe", 30)  # This will work correctly

# insert_patient_data("Jane Doe", "thirty")  # This will raise a TypeError since age should be an integer
# we should follow a strict schema for database operations to ensure data integrity and avoid runtime errors. 
# Using Pydantic can help enforce type validation and provide clear error messages when the input data does not conform to the expected types.

'''
- Python is a dynamically typed language, which means that variable types are determined at runtime. 
This flexibility can lead to unexpected errors if the data types are not properly validated.
'''

# Type hinting can help catch these errors early by specifying the expected types of function parameters and return values.

def insert_student_data(name: str, age: int):
    print(f"Inserting student data: Name={name}, Age={age}")
    
insert_student_data("Alice Smith", 22)  # This will work correctly

# However, Type hinting does not enforce type checking at runtime. Does not raise an error if the types do not match. 
# It is mainly for static analysis and documentation purposes. 
# If we try to pass an incorrect type, it will raise a TypeError at runtime.
# And, Type hinting alone does not enforce type checking at runtime; it is mainly for static analysis and documentation purposes.

# ---------------------------------------------------

def insert_employee_data(name: str, age: int):
    
    if type(name) == str and type(age) == int:
        print(f"Inserting employee data: Name={name}, Age={age}")
    else:
        raise TypeError("Invalid data types: Name must be a string and Age must be an integer.")
    
insert_employee_data("Bob Johnson", 45)  # This will work correctly

# But this approach can become cumbersome and repetitive, especially when dealing with multiple functions and complex data structures.
# Not scaleable for larger applications with many functions and data structures.

