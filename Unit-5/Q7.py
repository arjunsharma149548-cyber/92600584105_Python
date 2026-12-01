# Q7. Handle missing data using dropna() and fillna()
# Install: pip install pandas

import pandas as pd

data = {
    "Name": ["Aman", "Riya", None, "Neha"],
    "Age": [21, None, 20, 23],
    "Marks": [85, 92, None, 88]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

print("\\nRows after dropna():")
print(df.dropna())

print("\\nFill missing names:")
print(df["Name"].fillna("Unknown"))

print("\\nFill missing numeric values with column mean:")
filled_df = df.copy()
filled_df["Age"] = filled_df["Age"].fillna(filled_df["Age"].mean())
filled_df["Marks"] = filled_df["Marks"].fillna(filled_df["Marks"].mean())
filled_df["Name"] = filled_df["Name"].fillna("Unknown")
print(filled_df)
