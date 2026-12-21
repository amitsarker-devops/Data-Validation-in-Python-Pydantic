"""Small isolated examples of all four Pydantic v2 field-validator modes."""

from typing import Any

from pydantic import BaseModel, field_validator


class BeforeExample(BaseModel):
    # The validator sees the original input before int parsing.
    quantity: int

    @field_validator("quantity", mode="before")
    @classmethod
    def convert_digit_text(cls, value: Any) -> Any:
        if isinstance(value, str):
            return value.strip()
        return value


class AfterExample(BaseModel):
    # The validator sees an already-parsed integer.
    quantity: int

    @field_validator("quantity", mode="after")
    @classmethod
    def quantity_must_be_positive(cls, value: int) -> int:
        if value <= 0:
            raise ValueError("quantity must be greater than zero")
        return value


class PlainExample(BaseModel):
    # Plain mode replaces normal Pydantic validation for this field.
    # This validator explicitly checks the input and returns an integer.
    quantity: int

    @field_validator("quantity", mode="plain")
    @classmethod
    def parse_quantity_without_normal_validation(cls, value: Any) -> int:
        if isinstance(value, bool):
            raise ValueError("boolean is not an accepted quantity")

        try:
            parsed = int(value)
        except (TypeError, ValueError):
            raise ValueError("quantity must be convertible to an integer")

        if parsed <= 0:
            raise ValueError("quantity must be greater than zero")

        return parsed


class WrapExample(BaseModel):
    # Wrap mode can inspect input, call normal validation, and inspect output.
    quantity: int

    @field_validator("quantity", mode="wrap")
    @classmethod
    def validate_with_handler(cls, value: Any, handler):
        # Example preprocessing: trim whitespace before normal int validation.
        if isinstance(value, str):
            value = value.strip()

        parsed_value = handler(value)  # Runs Pydantic's normal validation.

        if parsed_value > 100:
            raise ValueError("quantity must not exceed 100")

        return parsed_value
