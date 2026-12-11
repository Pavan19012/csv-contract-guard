
import pandas as pd
from app.analyzer import analyze_csv


# TEST 1: Check duplicate records
def test_analyze_csv_counts_duplicates():

    data = {
        "name": ["Rahul", "Priya", "Rahul"],
        "age": [20, 21, 20],
        "email": [
            "rahul@gmail.com",
            "priya@gmail.com",
            "rahul@gmail.com"
        ]
    }

    df = pd.DataFrame(data)
    result = analyze_csv(df)

    assert result["file_summary"]["total_records"] == 3
    assert result["data_quality"]["total_duplicates"] == 1


# TEST 2: Check missing values and blank rows
def test_analyze_csv_counts_missing_values():

    data = {
        "name": ["Rahul", "Priya", None, "Aman"],
        "age": [20, None, None, 19],
        "email": [
            "rahul@gmail.com",
            "priya@gmail.com",
            None,
            "aman@gmail.com"
        ]
    }

    df = pd.DataFrame(data)
    result = analyze_csv(df)

    assert result["data_quality"]["total_missing_values"] == 4
    assert result["data_quality"]["blank_rows"] == 1


# TEST 3: Check an empty DataFrame
def test_analyze_csv_handles_empty_dataframe():

    df = pd.DataFrame(columns=["name", "age", "email"])

    result = analyze_csv(df)

    assert result["file_summary"]["total_records"] == 0
    assert result["file_summary"]["total_columns"] == 3

    assert result["data_quality"]["total_missing_values"] == 0
    assert result["data_quality"]["total_duplicates"] == 0
    assert result["data_quality"]["blank_rows"] == 0


# TEST 4: Check whitespace-only missing values
def test_analyze_csv_counts_whitespace_values():

    data = {
        "name": ["Rahul", "Priya", "   ", "Aman"],
        "age": [20, 21, "   ", 19],
        "email": [
            "rahul@gmail.com",
            "   ",
            "   ",
            "aman@gmail.com"
        ]
    }

    df = pd.DataFrame(data)
    result = analyze_csv(df)

    quality = result["data_quality"]

    assert quality["total_missing_values"] == 4

    assert quality["missing_values"]["name"] == 1
    assert quality["missing_values"]["age"] == 1
    assert quality["missing_values"]["email"] == 2

    assert quality["blank_rows"] == 1
