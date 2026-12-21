# Type Validation in Python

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

# ----------------------------------------------------------------------------------------------------------------------------------------------

def insert_employee_data(name: str, age: int):
    
    if type(name) == str and type(age) == int:
        print(f"Inserting employee data: Name={name}, Age={age}")
    else:
        raise TypeError("Invalid data types: Name must be a string and Age must be an integer.")
    
insert_employee_data("Bob Johnson", 45)  # This will work correctly

# But this approach can become cumbersome and repetitive, especially when dealing with multiple functions and complex data structures.
# Not scaleable for larger applications with many functions and data structures.

def update_employee_data(name: str, age: int):
    if type(name) == str and type(age) == int:
        print(f"Updating employee data: Name={name}, Age={age}")
    else:
        raise TypeError("Invalid data types: Name must be a string and Age must be an integer.")
    
update_employee_data("Charlie Brown", 38)  # This will work correctly

# We are writing same type checking logic in multiple functions, which is not efficient and can lead to code duplication.
# If we add more employee data, we would have to repeat the same type checking logic in each function -
# which is not efficient and can lead to code duplication.

#------------------------------------------------------------------------------------------------------------------------------------------------

# Data validation in Python

# Data validation is the process of ensuring that the input data meets certain criteria before it is processed or stored.

def insert_patient_data_with_validation(name: str, age: int):
    if not isinstance(name, str):
        raise ValueError("Name must be a string.")
    if not isinstance(age, int):
        raise ValueError("Age must be an integer.")
    
    print(f"Inserting patient data: Name={name}, Age={age}")
    
insert_patient_data_with_validation("David Lee", 29)  # This will work correctly

# Each variable requires its own validation logic, which can become repetitive and error-prone as the number of variables increases.

#------------------------------------------------------------------------------------------------------------------------------------------------

'''
Here, we are required to write a lot of boilerplate code manually just to create a single production-grade function.
And, here comes pydantic!!
'''
