import pandas as pd
import json

# Load cleaned dataset
df = pd.read_csv("data/clean.csv")

# Load category information
with open("data/US_category_id.json", "r", encoding="utf-8") as file:
    categories = json.load(file)

# Create category dictionary
category_dict = {
    int(item["id"]): item["snippet"]["title"]
    for item in categories["items"]
}

# Add category names
df["category_title"] = df["category_id"].map(category_dict)

print("=" * 60)
print("YOUTUBE TRENDING VIDEOS - DATA ANALYSIS")
print("=" * 60)

# Question 1: Which channels appear most frequently?
print("\nQ1: TOP 10 TRENDING CHANNELS")

top_channels = df["channel_title"].value_counts().head(10)
print(top_channels)

# Question 2: Which categories receive highest average views?
print("\nQ2: TOP 10 CATEGORIES BY AVERAGE VIEWS")

category_views = (
    df.groupby("category_title")["views"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
)
print(category_views)

# Question 3: Which categories have highest engagement?
print("\nQ3: TOP 10 CATEGORIES BY ENGAGEMENT RATE")

category_engagement = (
    df.groupby("category_title")["engagement_rate"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
)
print(category_engagement)

# Question 4: Relationship between views and likes
print("\nQ4: RELATIONSHIP BETWEEN VIEWS AND LIKES")

correlation = df["views"].corr(df["likes"])
print("Correlation between views and likes:", correlation)

# Question 5: Average views over trending dates
print("\nQ5: AVERAGE VIEWS OVER TRENDING DATES")

daily_views = (
    df.groupby("trending_date")["views"]
    .mean()
    .sort_index()
)
print(daily_views)

print("\nDATA ANALYSIS COMPLETED SUCCESSFULLY!")