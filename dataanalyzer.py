import pandas as pd
import json


class DataAnalyzer:

    def __init__(self, file_path):
        self.file_path = file_path
        self.df = None

    def load(self):
        self.df = pd.read_csv(self.file_path)

        print("Dataset Loaded Successfully!")
        print("Dataset Shape:", self.df.shape)

        return self.df

# Final Project Summary
    def project_summary(self):

        print("\n" + "=" * 55)
        print("       YOUTUBE TRENDING VIDEOS - PROJECT SUMMARY")
        print("=" * 55)

        print("Total Records:", len(self.df))
        print("Total Channels:", self.df["channel_title"].nunique())
        print("Total Categories:", self.df["category_title"].nunique())

        print("\nPROJECT FINDINGS:")

        print("1. Top Trending Channel: ",
              self.df["channel_title"].value_counts().idxmax())

        print("2. Highest Average Views Category: ",
              self.df.groupby("category_title")["views"]
              .mean().idxmax())

        print("3. Highest Engagement Category: ",
              self.df.groupby("category_title")["engagement_rate"]
              .mean().idxmax())

        print("4. Views-Likes Correlation: ",
              round(self.df["views"].corr(self.df["likes"]), 4))

        print("\nPROJECT ANALYSIS COMPLETED SUCCESSFULLY!")
        print("=" * 55)    

    # NEW METHOD: Data Cleaning
    def clean(self):
        if self.df is None:
            self.load()

        self.df = self.df.drop_duplicates()

        self.df["description"] = self.df["description"].fillna("")
        self.df["tags"] = self.df["tags"].fillna("")

        numeric_columns = [
            "views", "likes", "dislikes", "comment_count"
        ]

        for column in numeric_columns:
            self.df[column] = pd.to_numeric(
                self.df[column], errors="coerce"
            ).fillna(0)

        self.df = self.df[self.df["views"] > 0].copy()

        self.df["engagement_rate"] = (
            (self.df["likes"] + self.df["comment_count"])
            / self.df["views"]
        ) * 100

        print("\nData Cleaning Completed!")
        print("Cleaned Dataset Shape:", self.df.shape)

        return self.df

    # Convert Category IDs into Category Names
    def add_category_names(self):

        with open(
            "data/US_category_id.json",
            "r",
            encoding="utf-8"
        ) as file:
            categories = json.load(file)

        category_dict = {
            int(item["id"]): item["snippet"]["title"]
            for item in categories["items"]
        }

        self.df["category_title"] = (
            self.df["category_id"].map(category_dict)
        )

        print("\nCategory Names Added Successfully!")

        print("\nCategory Information:")
        print(
            self.df[
                ["category_id", "category_title"]
            ].drop_duplicates().head(10)
        )

        return self.df

# Research Question 1
    def answer_q1(self):

        print("\nTOP 10 TRENDING YOUTUBE CHANNELS")

        top_channels = (
            self.df["channel_title"]
            .value_counts()
            .head(10)
        )

        print(top_channels)

        return top_channels

# Research Question 2
    def answer_q2(self):

        print("\nTOP YOUTUBE CATEGORIES BY AVERAGE VIEWS")

        category_views = (
            self.df.groupby("category_title")["views"]
            .mean()
            .sort_values(ascending=False)
            .head(10)
        )

        print(
            category_views.to_string(
                float_format=lambda x: f"{x:,.0f}"
            )
        )

        return category_views

# Research Question 3
    def answer_q3(self):

        print("\nTOP YOUTUBE CATEGORIES BY ENGAGEMENT RATE")

        category_engagement = (
            self.df.groupby("category_title")["engagement_rate"]
            .mean()
            .sort_values(ascending=False)
            .head(10)
        )

        print(
            category_engagement.to_string(
                float_format=lambda x: f"{x:.2f}%"
            )
        )

        return category_engagement

# Research Question 4
    def answer_q4(self):

        print("\nRELATIONSHIP BETWEEN VIEWS AND LIKES")

        correlation = self.df["views"].corr(
            self.df["likes"]
        )

        print(f"\nCorrelation Coefficient: {correlation:.4f}")

        if correlation >= 0.7:
            print("Result: Strong Positive Relationship")

        elif correlation >= 0.3:
            print("Result: Moderate Positive Relationship")

        elif correlation > 0:
            print("Result: Weak Positive Relationship")

        elif correlation <= -0.7:
            print("Result: Strong Negative Relationship")

        elif correlation <= -0.3:
            print("Result: Moderate Negative Relationship")

        elif correlation < 0:
            print("Result: Weak Negative Relationship")

        else:
            print("Result: No Linear Relationship")

        return correlation   

# Research Question 5
    def answer_q5(self):

        print("\nAVERAGE YOUTUBE VIEWS OVER TIME")

        self.df["date"] = pd.to_datetime(
            self.df["trending_date"],
            format="%y.%d.%m",
            errors="coerce"
        )

        daily_views = (
            self.df.groupby("date")["views"]
            .mean()
            .sort_index()
        )

        print("\nChronological Average Views:")

        print(
            daily_views.to_string(
                float_format=lambda x: f"{x:,.0f}"
            )
        )

        return daily_views

# Create Object
analyzer = DataAnalyzer("data/clean.csv")

# Load Dataset
analyzer.load()

# Clean Dataset
analyzer.clean()

# Add Category Names
analyzer.add_category_names()

# Answer Research Question 1
analyzer.answer_q1()

# Answer Research Question 2
analyzer.answer_q2()

# Answer Research Question 3
analyzer.answer_q3()

# Answer Research Question 4
analyzer.answer_q4()

# Answer Research Question 5
analyzer.answer_q5()

# Display Final Project Summary
analyzer.project_summary()