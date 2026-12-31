Interactive EDA Dashboard — Spotify Tracks Dataset

1. Project Overview

This is an interactive Exploratory Data Analysis (EDA) dashboard built from scratch using Python, Pandas, NumPy, Matplotlib, Seaborn, and Streamlit. It allows users to explore 114,000 Spotify track records through KPI cards, 10 linked visualizations, and dynamic sidebar filters.

Course: Exploratory Data Analysis

Instructor: Ali Hassan Sherazi

Submission Date: 31 December 2026

2. Dataset Information

Dataset Name: Spotify Tracks Dataset (114,000 rows)

Source: Kaggle (https://www.kaggle.com/datasets/maharshipandya/-spotify-tracks-dataset)

License: Open Data / Kaggle Dataset License (Educational Use)

Storage: Original downloaded CSV file is placed inside the data/ folder.

Note on Date Column: This dataset does not contain a dedicated date/time column, so the Line Chart and Area Chart use an index/sequence fallback.

3. Project Folder Structure

dashboard_project/
├── data/
│   └── [original_dataset_file.csv]
├── notebooks/
│   └── analysis.ipynb
├── app.py
├── filters.py
├── charts.py
├── requirements.txt
└── README.md


4. Tech Stack

Python 3.x

Pandas & NumPy (Data loading, cleaning, filtering, aggregation)

Matplotlib & Seaborn (Visualizations & statistical plots)

Streamlit (Interactive web dashboard frontend)

5. Features & Visualizations

10 Required Charts

Pie Chart (Proportional distribution)

Histogram (Numerical frequency distribution)

Line Chart (Trend over sequence/index)

Bar Chart (Category comparison)

Scatter Plot (Relationship between two numerical variables)

Box Plot (Spread, median, and outliers)

Heatmap (Feature correlation matrix)

Area Chart (Cumulative trend over sequence/index)

Count Plot (Categorical frequency)

Violin Plot (Distribution and probability density)

Linked Dashboard Filters (Sidebar)

Category Filter (artists / categorical columns)

Primary Numeric Selector (e.g., popularity, energy, danceability)

Numerical Range Slider

Multi-Select Filter

Search / Text Keyword Filter

Reset / Clear Filters button (restores full dataset)

All filters are linked and dynamically update the KPI cards and all 10 charts simultaneously.

6. How to Run Locally

Clone or open the dashboard_project folder in your terminal.

Install dependencies:

pip install -r requirements.txt


Run the Streamlit app:

python -m streamlit run app.py --server.port 8501 --server.address 0.0.0.0


Open your browser and go to: http://localhost:8501

7. AWS EC2 Deployment

Hosted URL: http://<YOUR-EC2-PUBLIC-IP>:8501 (Replace with your actual EC2 Public IP)

Security Group Inbound Rule: Custom TCP, Port 8501, Source 0.0.0.0/0

Deployment Commands

sudo dnf update -y
sudo dnf install -y python3-pip git
pip3 install -r requirements.txt
nohup python3 -m streamlit run app.py --server.port 8501 --server.address 0.0.0.0 > streamlit.log 2>&1 &


8. Key Insights

Switching the Primary Numeric column from index/raw values (like Unnamed: 0) to meaningful metrics like popularity or energy reveals clear distributions and trends.

Filtering by artists and search keywords instantly updates all KPIs and charts together.

Using the Reset / Clear Filters button smoothly restores the complete 114,000-row dataset view.

Correlation heatmaps highlight relationships among audio features across the catalog.