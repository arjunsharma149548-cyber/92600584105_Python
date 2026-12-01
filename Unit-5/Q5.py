# Q5. Basic data analysis using Pandas DataFrame
# Install first: pip install pandas

import pandas as pd

data = {
    "Name": ["Aman", "Riya", "Karan", "Neha"],
    "Age": [21, 22, 20, 23],
    "Marks": [85, 92, 78, 88]
}

df = pd.DataFrame(data)

print("\\nComplete DataFrame:")
print(df)

print("\\nFirst two rows:")
print(df.head(2))

print("\\nDataFrame information:")
df.info()

print("\\nStatistical summary:")
print(df.describe())

print("\\nAverage marks:")
print(df["Marks"].mean())

print("\\nStudents scoring 85 or more:")
print(df[df["Marks"] >= 85])
