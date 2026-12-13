
import re
import pandas as pd


student_schema = {
    "name": {"type": "string", "required": True},
    "age": {"type": "integer", "required": True},
    "email": {"type": "string", "required": True},
    "phone": {"type": "string", "required": False}
}


EMAIL_PATTERN = (
    r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
)


def validate_columns(uploaded_columns):
    expected_col = {
        column
        for column, rules in student_schema.items()
        if rules["required"]
    }

    all_expected_col = set(student_schema.keys())
    up_col = set(uploaded_columns)

    missing_col = expected_col - up_col
    unexpected_col = up_col - all_expected_col

    return {
        "missing_column": sorted(missing_col),
        "unexpected_col": sorted(unexpected_col)
    }


def validate_required_fields(df):
    missing_values = {}

    for column, rules in student_schema.items():

        if not rules["required"]:
            continue

        if column not in df.columns:
            continue

        null_mask = df[column].isna()

        empty_mask = (
            df[column]
            .astype("string")
            .str.strip()
            .eq("")
            .fillna(False)
        )

        missing_mask = null_mask | empty_mask

        missing_rows = [
            position + 2
            for position, is_missing in enumerate(missing_mask.tolist())
            if is_missing
        ]

        if missing_rows:
            missing_values[column] = missing_rows

    return {
        "missing_values": missing_values
    }


def validate_data_types(df):
    invalid_values = {}

    for column, rules in student_schema.items():

        if column not in df.columns:
            continue

        if rules["type"] == "integer":

            converted = pd.to_numeric(
                df[column],
                errors="coerce"
            )

            # Identify missing values separately
            blank_mask = (
                df[column]
                .astype("string")
                .str.strip()
                .eq("")
                .fillna(False)
            )

            missing_mask = df[column].isna() | blank_mask

            # Detect invalid non-integer values only
            invalid_mask = (
                ~missing_mask
            ) & (
                converted.isna() | (converted % 1 != 0)
            )

            invalid = df.loc[invalid_mask, column]

            if not invalid.empty:
                invalid_values[column] = invalid.tolist()

    return {
        "invalid_values": invalid_values
    }


def validate_email_addresses(df):
    invalid_emails = {}

    if "email" not in df.columns:
        return {
            "invalid_emails": invalid_emails
        }

    for position, value in enumerate(df["email"].tolist()):

        # Missing values are handled by required-field validation
        if pd.isna(value):
            continue

        email = str(value).strip()

        if not email:
            continue

        if not re.fullmatch(EMAIL_PATTERN, email):
            invalid_emails.setdefault("email", []).append({
                "row": position + 2,
                "value": email
            })

    return {
        "invalid_emails": invalid_emails
    }


def validate(df):

    column_result = validate_columns(df.columns)

    required_field_result = validate_required_fields(df)

    type_data = validate_data_types(df)

    email_result = validate_email_addresses(df)

    is_valid = (
        len(column_result["missing_column"]) == 0
        and len(column_result["unexpected_col"]) == 0
        and len(required_field_result["missing_values"]) == 0
        and len(type_data["invalid_values"]) == 0
        and len(email_result["invalid_emails"]) == 0
    )

    return {
        "is_valid": is_valid,
        "column_result": column_result,
        "required_field_validation": required_field_result,
        "type_data_validation": type_data,
        "email_validation": email_result
    }


if __name__ == "__main__":

    df = pd.read_csv("samples/students_invalid_email.csv")

    result = validate(df)

    print(result)


