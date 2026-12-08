
import pandas as pd
from pathlib import Path

# Excel file ka location
project_folder = Path(__file__).resolve().parent.parent
file_path = project_folder / "Dataset" / "Amravati_Restaurant_20_Starter_Records.xlsx"

# Excel file read karna
df = pd.read_excel(file_path, sheet_name="Restaurants")

# Original data dekhna
print("Original Dataset:")
print(df.head())

# Dataset ki information
print("\nDataset Information:")
df.info()

# Missing values check karna
print("\nMissing Values:")
print(df.isnull().sum())

# Text columns ke extra spaces remove karna
text_columns = df.select_dtypes(include=["object", "str"]).columns

for col in text_columns:
    df[col] = df[col].apply(
        lambda x: x.strip() if isinstance(x, str) else x
    )

# Rating aur cost ko numeric banana
df["Rating_Zomato_Snapshot"] = pd.to_numeric(
    df["Rating_Zomato_Snapshot"], errors="coerce"
)

df["Cost_Per_Person_INR_Zomato_Snapshot"] = pd.to_numeric(
    df["Cost_Per_Person_INR_Zomato_Snapshot"], errors="coerce"
)

# Duplicate records remove karna
df = df.drop_duplicates(subset=["Restaurant_ID"])

# Invalid ratings ko missing banana
df.loc[
    ~df["Rating_Zomato_Snapshot"].between(0, 5),
    "Rating_Zomato_Snapshot"
] = pd.NA

# Restaurant name missing ho toh row remove karna
df = df.dropna(subset=["Restaurant_Name"])

# Cleaned CSV save karna
output_path = project_folder / "Dataset" / "Amravati_Restaurants_Cleaned.csv"
df.to_csv(output_path, index=False)

print("\nData Cleaning Completed!")
print("Total Restaurants:", len(df))
print("Cleaned file saved successfully!")
