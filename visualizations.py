
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project folders
base_path = Path(__file__).resolve().parent.parent
dataset_path = base_path / "Dataset"
output_path = base_path / "Charts"

output_path.mkdir(exist_ok=True)

# Load cleaned data
df = pd.read_csv(dataset_path / "Amravati_Restaurants_Cleaned.csv")

# Chart 1: Top 5 cuisine mentions
cuisine_counts = (
    df["Cuisine"]
    .dropna()
    .str.split(",")
    .explode()
    .str.strip()
    .value_counts()
    .head(5)
)

plt.figure(figsize=(9, 5))
cuisine_counts.sort_values().plot(kind="barh")
plt.title("Top 5 Cuisine Mentions")
plt.xlabel("Number of Mentions")
plt.ylabel("Cuisine")
plt.tight_layout()
plt.savefig(output_path / "top_5_cuisines.png")
plt.close()

# Chart 2: Restaurant rating distribution
plt.figure(figsize=(8, 5))
df["Rating_Zomato_Snapshot"].dropna().plot(
    kind="hist", bins=5, edgecolor="black"
)
plt.title("Restaurant Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Restaurants")
plt.tight_layout()
plt.savefig(output_path / "rating_distribution.png")
plt.close()

# Chart 3: Top 5 restaurants by cost per person
top_cost = df.nlargest(
    5, "Cost_Per_Person_INR_Zomato_Snapshot"
)

plt.figure(figsize=(9, 5))
plt.barh(
    top_cost["Restaurant_Name"],
    top_cost["Cost_Per_Person_INR_Zomato_Snapshot"]
)
plt.title("Top 5 Restaurants by Cost per Person")
plt.xlabel("Cost per Person (INR)")
plt.ylabel("Restaurant")
plt.tight_layout()
plt.savefig(output_path / "top_5_cost.png")
plt.close()

print("All 3 charts created successfully!")
print("Charts saved in:", output_path)
