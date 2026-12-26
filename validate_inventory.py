
import pandas as pd

INPUT = "practice-data-original.csv"

REQUIRED_COLUMNS = [
    "alert_id",
    "timestamp",
    "asset",
    "event",
    "severity",
    "source"
]

VALID_SEVERITIES = {"low", "medium", "high"}


def validate_data(df):
    errors = []

    if df.empty:
        errors.append("Input contains no records.")
        return errors

    missing_columns = set(REQUIRED_COLUMNS) - set(df.columns)

    if missing_columns:
        errors.append(f"Missing columns: {missing_columns}")
        return errors

    if df[REQUIRED_COLUMNS].isnull().any().any():
        errors.append("Missing values found.")

    invalid = set(df["severity"].dropna().str.lower()) - VALID_SEVERITIES

    if invalid:
        errors.append(f"Invalid severity: {invalid}")

    return errors


# T01: Normal input
df = pd.read_csv(INPUT, dtype={"alert_id": str})
normal_errors = validate_data(df)

print("T01 Normal Input:", "PASS" if not normal_errors else "FAIL")
print("Records:", len(df))
print("Assets:", df["asset"].nunique())

# T02: Empty input
empty_df = pd.DataFrame(columns=REQUIRED_COLUMNS)
empty_errors = validate_data(empty_df)

print("T02 Empty Input:", "PASS" if empty_errors else "FAIL")

# T03: Invalid severity
invalid_df = df.copy()
invalid_df.loc[invalid_df.index[0], "severity"] = "urgent"
invalid_errors = validate_data(invalid_df)

print("T03 Invalid Severity:", "PASS" if invalid_errors else "FAIL")

print("\nValidation completed.")
