# Q6. Create DataFrame from CSV or Excel files
# Install: pip install pandas openpyxl
# Put students.csv or students.xlsx in the same folder as this program.

import pandas as pd
from pathlib import Path

csv_file = Path("students.csv")
excel_file = Path("students.xlsx")

if csv_file.exists():
    df = pd.read_csv(csv_file)
    print("Data read from CSV:")
    print(df)
elif excel_file.exists():
    df = pd.read_excel(excel_file)
    print("Data read from Excel:")
    print(df)
else:
    print("No input file found. Creating sample CSV and DataFrame.")
    sample = pd.DataFrame({
        "Name": ["Aman", "Riya", "Karan"],
        "Marks": [85, 92, 78]
    })
    sample.to_csv("students.csv", index=False)
    print(sample)
    print("Sample file 'students.csv' created.")
