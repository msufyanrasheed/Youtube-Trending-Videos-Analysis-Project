# Import Libraries
import pandas as pd
import matplotlib.pyplot as plt
import json
import os

# Create charts folder
os.makedirs("charts", exist_ok=True)

# Load Cleaned Dataset
df = pd.read_csv("data/clean.csv")

# Load Category Information
with open("data/US_category_id.json", "r", encoding="utf-8") as file:
    categories = json.load(file)

# Create Category Dictionary
category_dict = {}

for item in categories["items"]:
    category_id = int(item["id"])
    category_name = item["snippet"]["title"]
    category_dict[category_id] = category_name

# Create category_title column
df["category_title"] = df["category_id"].map(category_dict)

# Check category column
print("Dataset Loaded Successfully!")
print("Dataset Shape:", df.shape)

print("\nCategory Column Check:")
print(df[["category_id", "category_title"]].head(10))

print("\nMissing Category Names:", df["category_title"].isna().sum())


# Chart 1: Top 10 Trending YouTube Channels

top_channels = df["channel_title"].value_counts().head(10)

plt.figure(figsize=(12, 6))

top_channels.sort_values().plot(
    kind="barh",
    color="skyblue",
    edgecolor="black"
)

plt.title("Top 10 Trending YouTube Channels")
plt.xlabel("Number of Trending Records")
plt.ylabel("YouTube Channel")

plt.tight_layout()

plt.savefig("charts/chart1_top_channels.png")

plt.show()

plt.close()

print("Chart 1 Created Successfully!")



# Chart 2: Average Views by Category

category_views = (
    df.groupby("category_title")["views"]
    .mean()
    .sort_values(ascending=False)
)

plt.figure(figsize=(12, 6))

category_views.plot(
    kind="bar",
    color="orange",
    edgecolor="black"
)

plt.title("Average Views by YouTube Category")
plt.xlabel("YouTube Category")
plt.ylabel("Average Views")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.savefig("charts/chart2_category_views.png")

plt.show()

plt.close()

print("Chart 2 Created Successfully!")



# Chart 3: Engagement Rate by Category

category_engagement = (
    df.groupby("category_title")["engagement_rate"]
    .mean()
    .sort_values(ascending=False)
)

plt.figure(figsize=(12, 6))

category_engagement.plot(
    kind="bar",
    color="lightgreen",
    edgecolor="black"
)

plt.title("Average Engagement Rate by YouTube Category")
plt.xlabel("YouTube Category")
plt.ylabel("Engagement Rate (%)")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.savefig("charts/chart3_engagement.png")

plt.show()

plt.close()

print("Chart 3 Created Successfully!")



# Chart 4: Relationship Between Views and Likes

plt.figure(figsize=(10, 6))

# Scatter Plot
plt.scatter(
    df["views"],
    df["likes"],
    alpha=0.4,
    color="blue",
    label="Videos"
)

# Add Straight Trendline
import numpy as np

x = df["views"].to_numpy()
y = df["likes"].to_numpy()

slope, intercept = np.polyfit(x, y, 1)

trendline = slope * x + intercept

plt.plot(
    x,
    trendline,
    color="red",
    linewidth=2,
    label="Trendline"
)

plt.title("Relationship Between Views and Likes")
plt.xlabel("Total Views")
plt.ylabel("Total Likes")

plt.legend()
plt.tight_layout()

plt.savefig("charts/chart4_views_likes.png")

plt.show()
plt.close()

print("Chart 4 Created Successfully!")



# Chart 5: Average Views Over Time

daily_views = (
    df.groupby("trending_date")["views"]
    .mean()
    .sort_index()
)

plt.figure(figsize=(14, 6))

plt.plot(
    daily_views.index,
    daily_views.values,
    marker="o",
    color="green",
    linewidth=2
)

plt.title("Average YouTube Views Over Time")
plt.xlabel("Trending Date")
plt.ylabel("Average Views")

plt.xticks(rotation=45, ha="right")

plt.grid(True, alpha=0.3)

plt.tight_layout()

plt.savefig("charts/chart5_views_over_time.png")

plt.show()

plt.close()

print("Chart 5 Created Successfully!")

print("\nALL 5 CHARTS CREATED SUCCESSFULLY!")