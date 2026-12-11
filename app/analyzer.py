
import pandas as pd

from app.schema import validate


def analyze_csv(df):

    # STEP 1: Get total records and columns
    rows, columns = df.shape

    # STEP 2: Detect normal missing values
    missing_mask = df.isna().copy()

    # STEP 3: Also detect empty and whitespace-only strings
    for column in df.columns:

        if (
            pd.api.types.is_object_dtype(df[column])
            or pd.api.types.is_string_dtype(df[column])
        ):

            blank_mask = (
                df[column]
                .astype("string")
                .str.strip()
                .eq("")
                .fillna(False)
            )

            missing_mask[column] = (
                missing_mask[column] | blank_mask
            )

    # STEP 4: Calculate missing values
    missing_values = missing_mask.sum()

    total_missing = int(missing_values.sum())

    # STEP 5: Identify completely blank rows
    blank_row_mask = missing_mask.all(axis=1)

    blank_rows = int(blank_row_mask.sum())

    # STEP 6: Exclude completely blank rows before duplicate counting
    non_blank_df = df.loc[~blank_row_mask]

    total_duplicates = int(non_blank_df.duplicated().sum())

    # STEP 7: Run schema validation
    schema_result = validate(df)

    # STEP 8: Generate final report
    return {
        "status": "completed",

        "file_summary": {
            "total_records": rows,
            "total_columns": columns
        },

        "data_quality": {
            "missing_values": missing_values.to_dict(),
            "total_missing_values": total_missing,
            "total_duplicates": total_duplicates,
            "blank_rows": blank_rows
        },

        "schema_validation": schema_result
    }
