"""Run this file to see the patient model and validator modes in action."""

from pydantic import ValidationError

from patient_model import Patient
from validator_modes import AfterExample, BeforeExample, PlainExample, WrapExample


def main() -> None:
    patient = Patient(
        name="  Amit Sarker  ",
        age=30,
        weight=75.2,
        married=False,
        allergies=["pollen", "dust"],
        contact_details={
            "email": "amit@example.com",
            "phone": "01712345678",
        },
        email="amit@hdfc.com",
        linkedin_url="https://www.linkedin.com/in/example",
    )

    print("Patient object:")
    print(patient)
    print("Stored name:", patient.name)

    print("\nValidator mode examples:")
    print("Before:", BeforeExample(quantity=" 12 "))
    print("After:", AfterExample(quantity=12))
    print("Plain:", PlainExample(quantity="12"))
    print("Wrap:", WrapExample(quantity=" 12 "))

    print("\nExpected validation error:")
    try:
        Patient(
            name="Amit",
            age=30,
            weight=75.2,
            email="amit@gmail.com",  # Syntax is valid, business domain is not allowed.
            linkedin_url="https://www.linkedin.com/in/example",
        )
    except ValidationError as exc:
        print(exc)


if __name__ == "__main__":
    main()
