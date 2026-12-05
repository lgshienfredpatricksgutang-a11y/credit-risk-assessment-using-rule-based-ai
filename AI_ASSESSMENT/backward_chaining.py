import pandas as pd

# Load cleaned dataset
df = pd.read_csv("credit_risk_cleaned.csv")

# Backward Chaining Rule System
def backward_rule(row):

    high_risk = False

    # Rule 1
    if row["cb_person_default_on_file"] == "Y":
        high_risk = True

    # Rule 2
    if row["loan_grade"] in ["D", "E", "F", "G"]:
        high_risk = True

    # Rule 3
    if row["loan_percent_income"] > 0.40:
        high_risk = True

    return int(high_risk)

# Apply rules
df["backward_prediction"] = df.apply(
    backward_rule,
    axis=1
)

# Show prediction counts
print(df["backward_prediction"].value_counts())

# Calculate accuracy manually
correct = (
    df["loan_status"] ==
    df["backward_prediction"]
).sum()

accuracy = correct / len(df)

print("Backward Accuracy:", accuracy)