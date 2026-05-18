import pandas as pd

# Run this script from the project root:
# python scripts/data_quality_audit.py

df = pd.read_csv("data/academic_operations_records.csv")

valid_terms = {"2025FA", "2026SP", "2026SU"}

checks = [
    ("Duplicate Student IDs", int(df.duplicated("student_id").sum())),
    ("Missing Term Codes", int(df["term_code"].isna().sum())),
    ("Invalid Term Codes", int((~df["term_code"].dropna().isin(valid_terms)).sum())),
    ("Missing Program Codes", int(df["program_code"].isna().sum())),
    ("Missing Advisor Assignment", int(df["advisor_assigned"].isna().sum())),
    ("Unknown Enrollment Status", int((df["enrollment_status"] == "Unknown").sum())),
    ("Zero Credit Hours", int((df["credit_hours"] == 0).sum())),
]

summary = pd.DataFrame(checks, columns=["quality_check", "record_count"])
summary.to_csv("data/quality_control_summary.csv", index=False)

print("\nAcademic Operations Quality Control Audit")
print("=" * 50)
print(summary)

print("\nPriority records for review:")
priority = df[
    df.duplicated("student_id", keep=False)
    | df["term_code"].isna()
    | ~df["term_code"].fillna("").isin(valid_terms)
    | df["program_code"].isna()
    | (df["enrollment_status"] == "Unknown")
]
print(priority.head(20))
