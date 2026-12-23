# Import Libraries
import pandas as pd
import numpy as np
import json

# Load Dataset
df = pd.read_csv("data/USvideos.csv")

# Load Category Information
with open("data/US_category_id.json", "r", encoding="utf-8") as file:
    categories = json.load(file)

print("Dataset Loaded Successfully!")


print("\nFirst Five Rows:")
print(df.head())

print("\nLast Five Rows:")
print(df.tail())

print("\nDataset Shape:")
print(df.shape)

print("\nTotal Rows:")
print(df.shape[0])

print("\nTotal Columns:")
print(df.shape[1])

print("\nAll Column Names:")
print(df.columns.tolist())

print("\nAll Column Names:")
print(df.columns.tolist())

print("\nStatistical Summary:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nTotal Duplicate Rows:")
print(df.duplicated().sum())

print("\nUnique Category IDs:")
print(df["category_id"].unique())

print("\nTotal Categories:")
print(df["category_id"].nunique())



# Create category dictionary
category_dict = {
    int(item["id"]): item["snippet"]["title"]
    for item in categories["items"]
}

# Create category title column
df["category_title"] = (
    df["category_id"].map(category_dict)
)

print("\nVideo Categories:")
print(df[["category_id", "category_title"]].head(10))

print("\nTop 10 Trending Channels:")

top_channels = (
    df["channel_title"]
    .value_counts()
    .head(10)
)

print(top_channels)

print("\nNumerical Columns:")

print(
    df.select_dtypes(include=np.number).columns.tolist()
)

print("\n" + "=" * 50)
print("YOUTUBE DATASET EXPLORATION COMPLETED")
print("=" * 50)

print("Total Videos:", len(df))
print("Total Channels:", df["channel_title"].nunique())
print("Total Categories:", df["category_id"].nunique())
print("Total Views:", df["views"].sum())
print("Average Views:", df["views"].mean())

print("\nEDA Completed Successfully!")