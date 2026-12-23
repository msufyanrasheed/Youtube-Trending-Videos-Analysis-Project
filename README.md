YouTube Trending Videos Analysis

Project Overview
YouTube Trending Videos Analysis is a Python-based data analysis project that explores trending YouTube videos to identify popular channels, analyze video categories, understand audience engagement, and discover trends through data visualization.
This project uses Python libraries including Pandas, NumPy, and Matplotlib to clean, analyze, and visualize real-world YouTube trending video data.

Project Objectives
- Explore YouTube trending video data.
- Clean and preprocess the dataset.
- Identify the most frequently trending YouTube channels.
- Compare average views across video categories.
- Analyze audience engagement rates.
- Study the relationship between views and likes.
- Visualize trends using different types of charts.

Dataset Information
Dataset: YouTube Trending Videos

Source: Kaggle
Dataset Link: https://www.kaggle.com/datasets/datasnaek/youtube-new

Country: United States (US)

Original Dataset:
- Total Records: 40,949
- Original Columns: 16

Cleaned Dataset:
- Total Records: 40,901
- Duplicate Records Removed: 48
- Additional Feature: Engagement Rate

Technologies and Libraries
- Python
- Pandas
- NumPy
- Matplotlib
- JSON
- Visual Studio Code
- Git and GitHub

Project Structure
Youtube-Trending-Videos-Analysis-Project/
│
├── data/
│   ├── USvideos.csv
│   ├── US_category_id.json
│   └── clean.csv
│
├── charts/
│   ├── chart1_top_channels.png
│   ├── chart2_category_views.png
│   ├── chart3_engagement.png
│   ├── chart4_views_likes.png
│   └── chart5_views_over_time.png
│
├── analysis.py
├── cleandata.py
├── dataanalyzer.py
├── eda.py
├── visualization.py
├── requirements.txt
└── README.md

Data Cleaning
The dataset was cleaned using Pandas.

The following operations were performed:
1. Removed duplicate records.
2. Handled missing values in selected columns.
3. Converted numerical columns into appropriate data types.
4. Removed records with zero or invalid views.
5. Created a new feature called Engagement Rate.

Engagement Rate Formula:
Engagement Rate = ((Likes + Comments) / Views) × 100

Research Questions

The project answers the following five research questions:
1. Which YouTube channels appear most frequently in trending records?
2. Which video categories have the highest average views?
3. Which video categories have the highest average engagement rate?
4. What is the relationship between video views and likes?
5. How do average video views change over time?

Key Findings

1. Top Trending Channel: ESPN appeared most frequently in the trending records.
2. Highest Average Views: Music category had the highest average views.
3. Highest Engagement: Music category had the highest average engagement rate.
4. Views and Likes Relationship: The correlation coefficient was 0.8492, indicating a strong positive relationship.
5. Time Analysis: Average views varied across the 205 recorded trending dates.

Data Visualizations

Five charts were created using Matplotlib:
1. Top 10 Trending YouTube Channels – Horizontal Bar Chart.
2. Average Views by Category – Bar Chart.
3. Average Engagement Rate by Category – Bar Chart.
4. Views vs Likes – Scatter Plot with Trendline.
5. Average Views Over Time – Line Chart.

All charts are saved in the "charts" folder.

Installation and Execution
1. Clone the Repository
git clone https://github.com/msufyanrasheed/Youtube-Trending-Videos-Analysis-Project.git

2. Open the Project Folder
cd Youtube-Trending-Videos-Analysis-Project

3. Install Required Libraries
pip install -r requirements.txt

4. Run the Project
Explore the dataset:

python eda.py

Clean the dataset:

python cleandata.py

Perform data analysis:

python analysis.py

Generate visualizations:

python visualization.py

Run the OOP-based analysis:

python dataanalyzer.py

Object-Oriented Programming

A custom Python class named "DataAnalyzer" was implemented.

It includes methods for:
- Loading the dataset.
- Cleaning data.
- Adding category names.
- Answering all five research questions.
- Generating a final project summary.

Team Members

This project was developed by the following team members:
1. M. Sufyan Rasheed — Roll No: 24-UON-0340
2. M. Usama Saeed — Roll No: 24-UON-0334

Division of Work
M. Sufyan Rasheed (24-UON-0340)
- Dataset collection and exploration.
- Data cleaning and preprocessing.
- Python-based data analysis.
- Object-Oriented Programming implementation.

M. Usama Saeed (24-UON-0334)
- Data visualization and chart generation.
- Research questions and findings.
- Project testing and documentation.
- GitHub repository management.

Note: Division of work ko apne actual contributions ke mutabiq adjust kar lena.

Conclusion

This project demonstrates how Python can be used to explore and analyze real-world YouTube trending video data. Through data cleaning, statistical analysis, research questions, and visualizations, the project provides useful insights into popular YouTube channels, video categories, audience engagement, and trends over time.

---

Course: Programming for AI

Semester: 5th Semester

University: University of Narowal

Instructor: Muhammad Zeeshan Javed

Session: Fall 2026