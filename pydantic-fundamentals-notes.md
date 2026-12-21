# Pydantic Fundamentals

## 1. Why Do We Need Pydantic?

Python uses **dynamic typing**. By default, Python does not strictly
enforce the data types written in function type hints.

For example:

``` python
def insert_patient(name: str, age: int):
    print(name, age)

insert_patient("Nitesh", "30")
```

Although `age` is annotated as `int`, Python does not automatically
reject `"30"` because it is a string.

This can be a problem when inserting data into a database because
database fields are expected to follow a defined schema.

For example:

  Field    Expected type
  -------- ---------------
  `name`   `str`
  `age`    `int`

Without validation, incorrect data may reach the database or application
logic.

**Key point:** Python type hints describe the expected types, but they
do not perform runtime validation by themselves.

## 2. What Is Pydantic?

**Pydantic** is a Python library that helps validate data using Python
type annotations.

It helps us:

-   Check whether input data matches the expected types.
-   Apply additional validation rules and constraints.
-   Convert compatible input values to the expected types when possible.
-   Work with validated data in a more structured way.

Pydantic helps reduce the amount of manual validation code we need to
write.

## 3. How Pydantic Works: Three Basic Steps

Pydantic's basic workflow can be understood in three steps:

1.  Define a Pydantic model.
2.  Create an object of that model using raw input data.
3.  Pass the validated object to a function.

### Step 1: Create a Pydantic Model

A Pydantic model is a Python class that inherits from `BaseModel`.

First, import `BaseModel`:

``` python
from pydantic import BaseModel
```

Create a class named `Patient` and inherit from `BaseModel`:

``` python
class Patient(BaseModel):
    name: str
    age: int
```

The class becomes a Pydantic model because it inherits from `BaseModel`.

Inside the class, we define the expected schema of our data.

  Field    Expected type
  -------- ---------------
  `name`   `str`
  `age`    `int`

Here:

-   `name: str` means the name is expected to be a string.
-   `age: int` means the age is expected to be an integer.

We can also define additional data-validation rules. For example, we can
require the age to be greater than zero. Those constraints can be added
later as needed.

**Step 1 takeaway:** Define the fields and expected data types in a
Pydantic model.

### Step 2: Create an Object Using Raw Input Data

First, create a dictionary containing the input data:

``` python
patient_info = {
    "name": "Nitesh",
    "age": 30
}
```

Now, create an object of the `Patient` model:

``` python
patient1 = Patient(**patient_info)
```

When the Pydantic model is instantiated, Pydantic validates the input
data against the model's schema.

It checks whether:

-   The required fields are present.
-   The values match the expected types, or can be converted to those
    types.
-   Any additional validation rules are satisfied.

For example, Pydantic may convert the string `"30"` into the integer
`30` when using its default, non-strict validation behaviour.

If the data does not satisfy the model's requirements, Pydantic raises a
`ValidationError`.

If validation succeeds, we get a Pydantic object that we can use in our
application.

**Step 2 takeaway:** Pass raw data to the model. Pydantic validates it
and creates a model object if validation succeeds.

### Understanding `**` in `Patient(**patient_info)`

The double asterisk (`**`) is Python's **dictionary unpacking** operator
when used in a function or class call.

Suppose we have:

``` python
patient_info = {
    "name": "Nitesh",
    "age": 30
}
```

This:

``` python
Patient(**patient_info)
```

is equivalent to:

``` python
Patient(name="Nitesh", age=30)
```

Python takes the dictionary's key-value pairs and passes them as keyword
arguments.

-   The key `"name"` becomes the keyword argument `name`.
-   The key `"age"` becomes the keyword argument `age`.

This is useful because we can pass all the dictionary values to the
model without writing each argument manually.

#### Without `**` unpacking

``` python
patient1 = Patient(
    name=patient_info["name"],
    age=patient_info["age"]
)
```

#### With `**` unpacking

``` python
patient1 = Patient(**patient_info)
```

Both approaches create the same kind of Pydantic object, provided the
dictionary keys match the model fields.

**Remember:**

  Operator   Common use in function calls
  ---------- ---------------------------------------------------
  `*`        Unpacks a list or tuple into positional arguments
  `**`       Unpacks a dictionary into keyword arguments

Example of `*`:

``` python
def add(a, b):
    return a + b

numbers = [10, 20]
print(add(*numbers))
```

Example of `**`:

``` python
def introduce(name, age):
    print(f"My name is {name}. I am {age} years old.")

person = {"name": "Nitesh", "age": 30}
introduce(**person)
```

Output:

``` text
My name is Nitesh. I am 30 years old.
```

Note: `**` only unpacks the dictionary. It does not validate the data or
create a Pydantic object by itself. Validation happens because the
unpacked values are passed to the `Patient` Pydantic model.

### Step 3: Pass the Validated Object to a Function

Previously, our function received `name` and `age` separately:

``` python
def insert_patient(name, age):
    # Insert patient data into the database
    pass
```

With Pydantic, we can change the function so that it receives a
`Patient` object:

``` python
def insert_patient(patient: Patient):
    print("Patient Name:", patient.name)
    print("Patient Age:", patient.age)
```

Here:

-   `patient` is the function parameter.
-   `Patient` is the expected type of object.
-   `patient.name` accesses the patient's name.
-   `patient.age` accesses the patient's age.

We use dot notation to access fields on the object.

Now call the function with the object created in Step 2:

``` python
insert_patient(patient1)
```

Output:

``` text
Patient Name: Nitesh
Patient Age: 30
```

The function receives the Pydantic object and can use its validated
data.

**Step 3 takeaway:** Pass the validated Pydantic object to the function
instead of passing separate raw values.

> Important: The `patient: Patient` type annotation documents the
> expected object type, but Python does not enforce that annotation at
> runtime by itself. The validation in this workflow happens when the
> Pydantic object is created.

## 4. Complete Example

``` python
from pydantic import BaseModel

# Step 1: Define the Pydantic model
class Patient(BaseModel):
    name: str
    age: int


# Step 2: Create raw input data
patient_info = {
    "name": "Nitesh",
    "age": 30
}

# Create a validated Pydantic object
patient1 = Patient(**patient_info)


# Step 3: Pass the Pydantic object to a function
def insert_patient(patient: Patient):
    print("Patient Name:", patient.name)
    print("Patient Age:", patient.age)


insert_patient(patient1)
```

## 5. The Overall Workflow

``` text
Raw input data
      |
      v
Python dictionary
      |
      v
Patient(**patient_info)
      |
      v
Pydantic validates the data
      |
      +---- Validation fails ---> ValidationError
      |
      v
Validated Patient object
      |
      v
insert_patient(patient1)
      |
      v
Application / database logic
```

## 6. Why Is This Approach Useful?

Without a validation library, programmers may need to write a lot of
manual validation and checking code.

Pydantic lets us define the expected schema in one model and reuse it
when creating objects.

This makes the code:

-   More structured.
-   Easier to read and maintain.
-   Less repetitive.
-   More reliable when handling incoming data.

**Key takeaway:** Pydantic acts as a validation layer between raw input
data and application logic. It helps ensure that data meets the model's
requirements before the application uses it.

------------------------------------------------------------------------

## Quick Revision

  -----------------------------------------------------------------------
  Concept                             Meaning
  ----------------------------------- -----------------------------------
  `BaseModel`                         Base class used to create Pydantic
                                      models

  Pydantic model                      Class defining the expected data
                                      schema

  Schema                              Fields, types, and validation
                                      requirements for data

  `Patient(**patient_info)`           Unpacks dictionary entries into
                                      keyword arguments and creates a
                                      model object

  `ValidationError`                   Error raised when input data fails
                                      validation

  `patient.name`                      Accesses the `name` field of the
                                      object

  `patient: Patient`                  Type annotation indicating that the
                                      function expects a `Patient` object
  -----------------------------------------------------------------------

### Three Steps to Remember

1.  **Model:** Define the expected fields and data types.
2.  **Instantiate:** Pass raw data to the model and let Pydantic
    validate it.
3.  **Use:** Pass the validated object to your function.
