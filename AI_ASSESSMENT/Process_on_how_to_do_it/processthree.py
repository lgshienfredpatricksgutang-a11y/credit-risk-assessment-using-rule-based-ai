import pandas as pd

df = pd.read_csv("credit_risk_dataset.csv")

df["person_emp_length"] = df["person_emp_length"].fillna(
    df["person_emp_length"].median()
)

df["loan_int_rate"] = df["loan_int_rate"].fillna(
    df["loan_int_rate"].median()
)

df.to_csv(
    "credit_risk_cleaned.csv",
    index=False
)

print("Dataset cleaned and saved.")