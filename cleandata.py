import pandas as pd
import numpy as np

# Load original dataset
df = pd.read_csv("data/USvideos.csv")

print("Original Dataset Shape:", df.shape)

# 1. Check missing values
print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# 2. Remove exact duplicate rows
duplicates = df.duplicated().sum()
print("\nDuplicate Rows:", duplicates)

df = df.drop_duplicates()

# 3. Handle missing values
df["description"] = df["description"].fillna("")
df["tags"] = df["tags"].fillna("")
df["channel_title"] = df["channel_title"].fillna("Unknown")
df["title"] = df["title"].fillna("Unknown")

# 4. Convert numerical columns
numeric_columns = [
    "views",
    "likes",
    "dislikes",
    "comment_count"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")
    df[column] = df[column].fillna(0)

# 5. Remove records with zero views
df = df[df["views"] > 0].copy()

# 6. Create engagement rate
df["engagement_rate"] = (
    (df["likes"] + df["comment_count"])
    / df["views"]
) * 100

# 7. Save cleaned dataset
df.to_csv("data/clean.csv", index=False)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nCleaned Dataset Shape:", df.shape)
print("\nCleaned Dataset Saved Successfully!")