# Pydantic Field Validation – Beginner Codebase

A small, GitHub-ready project covering Pydantic v2 field types, constraints, custom field validators, transformations, and validator modes.

## What you'll learn

- Built-in types: `EmailStr` and `AnyUrl`
- Required and optional fields
- `Field()` constraints: `gt`, `ge`, `lt`, `le`, `min_length`, `max_length`
- `Annotated` for attaching constraints and metadata
- `@field_validator` for custom validation and transformations
- Validator modes: `before`, `after`, `plain`, and `wrap`
- How to run examples and tests

## Project structure

```text
pydantic-field-validator-codebase/
├── README.md
├── requirements.txt
├── patient_model.py
├── validator_modes.py
├── demo.py
└── tests/
    └── test_patient_model.py
```

## 1. Set up the project

Use Python 3.10 or newer.

```bash
python -m venv .venv
source .venv/bin/activate        # Linux/macOS
# .venv\Scripts\activate         # Windows

pip install -r requirements.txt
```

## 2. Run the demo

```bash
python demo.py
```

## 3. Run the tests

```bash
pytest -q
```

## Main model example

```python
from typing import Annotated
from pydantic import BaseModel, EmailStr, Field

class Patient(BaseModel):
    name: Annotated[str, Field(min_length=1, max_length=50)]
    age: int = Field(gt=0, lt=120)
    email: EmailStr
```

## `@field_validator` modes

| Mode | When it runs | Value received |
|---|---|---|
| `before` | Before Pydantic's normal field parsing | Raw input (`Any`) |
| `after` | After normal field validation | Parsed value of the declared type |
| `plain` | Instead of Pydantic's normal field validation | Raw input; validator is responsible for returning a suitable value |
| `wrap` | Around Pydantic's normal field validation | Raw input plus a handler that can run normal validation |

`after` is the default mode.

### Important notes

- A `before` validator should generally accept `Any`, because raw input can be any Python object.
- An `after` validator receives a value that has passed the field's normal validation.
- A `plain` validator terminates the normal validation process. It can therefore allow values that do not match the field annotation if you return them. Use it carefully.
- A `wrap` validator decides whether, when, and how often to call the supplied `handler`.
- Validators should normally return the value. Raise `ValueError` when the input violates a business rule.
- `EmailStr` requires the `email-validator` package, included in `requirements.txt`.
- `Optional[T]` means `T | None`; it does not by itself make a field omittable. Give it a default such as `= None`.
- Pydantic v2 can coerce some compatible input values by default. Use `strict=True` when coercion should be rejected.
- `EmailStr` checks email syntax, while the example domain validator adds a separate business rule. It does not prove that an email address exists or that the user owns it.

## GitHub commands

From the project folder:

```bash
git init
git add .
git commit -m "Add Pydantic field validation examples"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/pydantic-field-validator-codebase.git
git push -u origin main
```

Replace the remote URL with your own GitHub repository URL.
