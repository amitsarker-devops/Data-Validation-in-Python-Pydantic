"""A practical Pydantic v2 model with built-in and custom field validation."""

from typing import Annotated

from pydantic import AnyUrl, BaseModel, EmailStr, Field, field_validator


class Patient(BaseModel):
    # Field constraints and documentation metadata
    name: Annotated[
        str,
        Field(
            min_length=1,
            max_length=50,
            title="Patient name",
            description="Patient's name; maximum 50 characters.",
            examples=["Amit", "Nitesh"],
        ),
    ]

    age: int = Field(gt=0, lt=120, description="Age must be between 1 and 119.")

    # strict=True rejects a string such as "75.2"; pass 75.2 as a float.
    weight: Annotated[
        float,
        Field(gt=0, strict=True, description="Weight must be a positive number."),
    ]

    married: bool = False

    # Optional field: it can be omitted, and its default is None.
    allergies: Annotated[
        list[str] | None,
        Field(default=None, max_length=5, description="Up to five allergies."),
    ]

    # Every key and value must be a string.
    contact_details: dict[str, str] = Field(default_factory=dict)

    email: EmailStr
    linkedin_url: AnyUrl

    @field_validator("name", mode="before")
    @classmethod
    def strip_name_input(cls, value):
        """Trim whitespace from the raw name before normal string validation."""
        if isinstance(value, str):
            return value.strip()
        return value

    @field_validator("name")
    @classmethod
    def uppercase_name(cls, value: str) -> str:
        """After string validation, store the name in uppercase."""
        return value.upper()

    @field_validator("email")
    @classmethod
    def allow_selected_email_domains(cls, value: EmailStr) -> EmailStr:
        """Apply a business rule: only hdfc.com and icici.com are allowed."""
        allowed_domains = {"hdfc.com", "icici.com"}
        domain = str(value).rsplit("@", maxsplit=1)[-1].lower()

        if domain not in allowed_domains:
            raise ValueError("Email domain must be hdfc.com or icici.com")

        return value
