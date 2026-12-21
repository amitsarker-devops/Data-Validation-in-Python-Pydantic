import pytest
from pydantic import ValidationError

from patient_model import Patient
from validator_modes import AfterExample, BeforeExample, PlainExample, WrapExample


def valid_patient_data():
    return {
        "name": "  Amit  ",
        "age": 30,
        "weight": 75.2,
        "email": "amit@hdfc.com",
        "linkedin_url": "https://www.linkedin.com/in/example",
    }


def test_name_is_trimmed_and_uppercase():
    patient = Patient(**valid_patient_data())
    assert patient.name == "AMIT"


def test_allowed_email_domain_is_accepted():
    patient = Patient(**valid_patient_data())
    assert str(patient.email) == "amit@hdfc.com"


def test_unapproved_email_domain_is_rejected():
    data = valid_patient_data()
    data["email"] = "amit@gmail.com"

    with pytest.raises(ValidationError):
        Patient(**data)


def test_invalid_email_is_rejected():
    data = valid_patient_data()
    data["email"] = "not-an-email"

    with pytest.raises(ValidationError):
        Patient(**data)


def test_missing_optional_allergies_is_allowed():
    patient = Patient(**valid_patient_data())
    assert patient.allergies is None


def test_too_many_allergies_are_rejected():
    data = valid_patient_data()
    data["allergies"] = ["a", "b", "c", "d", "e", "f"]

    with pytest.raises(ValidationError):
        Patient(**data)


def test_strict_weight_rejects_string():
    data = valid_patient_data()
    data["weight"] = "75.2"

    with pytest.raises(ValidationError):
        Patient(**data)


def test_before_validator_trims_input_before_int_parsing():
    assert BeforeExample(quantity=" 12 ").quantity == 12


def test_after_validator_rejects_non_positive_value():
    with pytest.raises(ValidationError):
        AfterExample(quantity=0)


def test_plain_validator_parses_and_checks_value():
    assert PlainExample(quantity="12").quantity == 12


def test_wrap_validator_calls_normal_validation():
    assert WrapExample(quantity=" 12 ").quantity == 12


def test_wrap_validator_applies_extra_rule():
    with pytest.raises(ValidationError):
        WrapExample(quantity=101)
