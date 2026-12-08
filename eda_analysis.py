
import pandas as pd
from pathlib import Path

# Project folder
project_folder = Path(__file__).resolve().parent.parent

# Cleaned CSV read karna
file_path = project_folder / "Dataset" / "Amravati_Restaurants_Cleaned.csv"
df = pd.read_csv(file_path)

print("===== AMRAVATI RESTAURANT ANALYSIS =====")

# 1. Total Restaurants
print("\n1. Total Restaurants:")
print(len(df))

# 2. Average Rating
print("\n2. Average Rating:")
print(round(df["Rating_Zomato_Snapshot"].mean(), 2))

# 3. Highest Rated Restaurant
print("\n3. Highest Rated Restaurant:")
best = df.loc[df["Rating_Zomato_Snapshot"].idxmax()]
print(best["Restaurant_Name"], "-", best["Rating_Zomato_Snapshot"])

# 4. Average Cost Per Person
print("\n4. Average Cost Per Person:")
print("Rs.", round(df["Cost_Per_Person_INR_Zomato_Snapshot"].mean(), 2))

# 5. Cuisine Wise Restaurant Count
print("\n5. Cuisine Wise Restaurant Count:")
print(df["Cuisine"].value_counts())


# Individual cuisine analysis

print("\n===== INDIVIDUAL CUISINE ANALYSIS =====")

all_cuisines = df["Cuisine"].dropna().str.split(";")

cuisine_counts = all_cuisines.explode().str.strip().value_counts()

print(cuisine_counts)

print("\nTop 5 Popular Cuisines:")
print(cuisine_counts.head(5))


print("\n===== RATING ANALYSIS =====")

rating_ranges = pd.cut(
    df["Rating_Zomato_Snapshot"],
    bins=[0, 3, 3.5, 4, 4.5, 5],
    labels=["0-3", "3-3.5", "3.5-4", "4-4.5", "4.5-5"],
    include_lowest=True
)

print("\nRestaurants in Each Rating Range:")
print(rating_ranges.value_counts().sort_index())

print("\nRating Statistics:")
print(df["Rating_Zomato_Snapshot"].describe())


print("\n===== COST ANALYSIS =====")

cost = df["Cost_Per_Person_INR_Zomato_Snapshot"]

print("\nMinimum Cost Per Person:")
print("Rs.", cost.min())

print("\nMaximum Cost Per Person:")
print("Rs.", cost.max())

print("\nAverage Cost Per Person:")
print("Rs.", round(cost.mean(), 2))

print("\nMost Expensive Restaurants:")
print(
    df.nlargest(
        5,
        "Cost_Per_Person_INR_Zomato_Snapshot"
    )[[
        "Restaurant_Name",
        "Cost_Per_Person_INR_Zomato_Snapshot"
    ]]
)
