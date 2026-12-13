
import pandas as pd

from app.schema import (
    validate_columns,
    validate_data_types,
    validate_required_fields,
    validate_email_addresses,
    validate
)


# TEST 1: Check missing and unexpected columns
def test_validate_columns():

    uploaded_columns = ["name", "age", "phone", "city"]

    result = validate_columns(uploaded_columns)

    assert set(result["missing_column"]) == {"email"}
    assert set(result["unexpected_col"]) == {"city"}


# TEST 2: Check valid column structure
def test_validate_columns_with_valid_columns():

    uploaded_columns = ["name", "age", "email"]

    result = validate_columns(uploaded_columns)

    assert result["missing_column"] == []
    assert result["unexpected_col"] == []


# TEST 3: Check invalid data types
def test_validate_data_types():

    data = {
        "name": ["Rahul", "Priya"],
        "age": [20, "twentyone"],
        "email": ["rahul@gmail.com", "priya@gmail.com"]
    }

    df = pd.DataFrame(data)

    result = validate_data_types(df)

    assert result["invalid_values"]["age"] == ["twentyone"]


# TEST 4: Check valid data types
def test_validate_data_types_with_valid_data():

    data = {
        "name": ["Rahul", "Priya"],
        "age": [20, 21],
        "email": ["rahul@gmail.com", "priya@gmail.com"]
    }

    df = pd.DataFrame(data)

    result = validate_data_types(df)

    assert result["invalid_values"] == {}


# TEST 5: Check complete CSV validation
def test_validate_complete_csv():

    data = {
        "name": ["Rahul", "Priya"],
        "age": [20, 21],
        "email": ["rahul@gmail.com", "priya@gmail.com"]
    }

    df = pd.DataFrame(data)

    result = validate(df)

    assert result["is_valid"] is True
    assert result["column_result"]["missing_column"] == []
    assert result["column_result"]["unexpected_col"] == []
    assert result["type_data_validation"]["invalid_values"] == {}
    assert result["required_field_validation"]["missing_values"] == {}


# TEST 6: Detect missing email values
def test_validate_required_fields_missing_email():

    data = {
        "name": ["Rahul", "Priya"],
        "age": [20, 21],
        "email": ["rahul@gmail.com", None]
    }

    df = pd.DataFrame(data)

    result = validate_required_fields(df)

    assert result["missing_values"] == {
        "email": [3]
    }


# TEST 7: Detect empty strings
def test_validate_required_fields_empty_string():

    data = {
        "name": ["Rahul", "Priya"],
        "age": [20, 21],
        "email": ["rahul@gmail.com", ""]
    }

    df = pd.DataFrame(data)

    result = validate_required_fields(df)

    assert result["missing_values"] == {
        "email": [3]
    }


# TEST 8: Detect whitespace-only values
def test_validate_required_fields_whitespace():

    data = {
        "name": ["Rahul", "   "],
        "age": [20, 21],
        "email": ["rahul@gmail.com", "priya@gmail.com"]
    }

    df = pd.DataFrame(data)

    result = validate_required_fields(df)

    assert result["missing_values"] == {
        "name": [3]
    }


# TEST 9: Optional phone field can be missing
def test_validate_required_fields_optional_phone():

    data = {
        "name": ["Rahul", "Priya"],
        "age": [20, 21],
        "email": ["rahul@gmail.com", "priya@gmail.com"],
        "phone": [None, None]
    }

    df = pd.DataFrame(data)

    result = validate_required_fields(df)

    assert result["missing_values"] == {}


# TEST 10: Accept valid email addresses
def test_validate_email_addresses_valid():

    data = {
        "name": ["Rahul", "Priya"],
        "age": [20, 21],
        "email": ["rahul@gmail.com", "priya@yahoo.in"]
    }

    df = pd.DataFrame(data)

    result = validate_email_addresses(df)

    assert result["invalid_emails"] == {}


# TEST 11: Detect invalid email addresses
def test_validate_email_addresses_invalid():

    data = {
        "name": ["Rahul", "Priya", "Aman"],
        "age": [20, 21, 19],
        "email": ["rahul@", "hello", "priya.com"]
    }

    df = pd.DataFrame(data)

    result = validate_email_addresses(df)

    assert result["invalid_emails"] == {
        "email": [
            {"row": 2, "value": "rahul@"},
            {"row": 3, "value": "hello"},
            {"row": 4, "value": "priya.com"}
        ]
    }


# TEST 12: Missing emails are handled separately
def test_validate_email_addresses_missing_values():

    data = {
        "name": ["Rahul", "Priya"],
        "age": [20, 21],
        "email": [None, "priya@gmail.com"]
    }

    df = pd.DataFrame(data)

    result = validate_email_addresses(df)

    assert result["invalid_emails"] == {}


# TEST 13: Complete validation rejects invalid emails
def test_validate_complete_csv_with_invalid_email():

    data = {
        "name": ["Rahul", "Priya"],
        "age": [20, 21],
        "email": ["rahul@", "priya@gmail.com"]
    }

    df = pd.DataFrame(data)

    result = validate(df)

    assert result["is_valid"] is False

    assert result["email_validation"]["invalid_emails"] == {
        "email": [
            {"row": 2, "value": "rahul@"}
        ]
    }


# TEST 14: Missing age values should not be reported as invalid types
def test_validate_data_types_excludes_missing_age():

    data = {
        "name": ["Rahul", "Priya", "Aman"],
        "age": ["", "abc", "20.5"],
        "email": [
            "rahul@gmail.com",
            "priya@gmail.com",
            "aman@gmail.com"
        ]
    }

    df = pd.DataFrame(data)

    result = validate_data_types(df)

    assert result["invalid_values"]["age"] == ["abc", "20.5"]
