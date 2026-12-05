import pandas as pd
from sklearn.metrics import accuracy_score

df = pd.read_csv("credit_risk_cleaned.csv")

def forward_rule(row):

    if row["loan_percent_income"] > 0.35:
        return 1

    if row["cb_person_default_on_file"] == "Y":
        return 1

    return 0

# Create predictions
df["forward_prediction"] = df.apply(
    forward_rule,
    axis=1
)

# Show prediction counts
print(df["forward_prediction"].value_counts())

# Calculate accuracy
accuracy = accuracy_score(
    df["loan_status"],
    df["forward_prediction"]
)

print("Accuracy:", accuracy)