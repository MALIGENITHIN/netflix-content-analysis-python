## 📊 Netflix Data Analysis Project

### 🔍 Overview

This project performs an exploratory data analysis (EDA) on a Netflix dataset to derive meaningful insights about content distribution, trends, and patterns. The analysis focuses on understanding the composition of movies and TV shows, geographical contributions, growth over time, genre popularity, and content ratings using data visualization techniques.

### 🎯 Objectives

* Analyze the distribution of Movies and TV Shows on Netflix
* Identify top countries contributing content
* Examine year-wise growth of content additions
* Discover the most popular genres
* Understand the distribution of content ratings

### 🛠️ Tech Stack

* **Python**
* **Pandas** – Data manipulation and analysis
* **Matplotlib** – Data visualization
* **Seaborn** – Statistical data visualization

### 📂 Dataset

The dataset contains information about Netflix titles, including attributes such as:

* Type (Movie / TV Show)
* Country
* Date Added
* Genre (Listed In)
* Rating

### 📈 Key Features & Analysis

* **Content Distribution Analysis**
  Evaluates the proportion of Movies versus TV Shows using count plots.

* **Country-wise Analysis**
  Handles missing values and identifies the top 10 countries producing Netflix content through bar visualizations.

* **Trend Analysis Over Years**
  Converts and processes date information to analyze the growth of content added over time using line charts.

* **Genre Analysis**
  Extracts and analyzes multiple genres per title to determine the most frequent categories on Netflix.

* **Rating Analysis**
  Examines the distribution of content ratings and visualizes the most common ratings.

### 📊 Results & Insights

* Movies dominate the Netflix platform compared to TV Shows
* A few countries contribute significantly to the majority of content
* There is a noticeable increase in content addition over the years
* Certain genres and ratings are more prevalent across the platform

### ▶️ How to Run

1. Clone the repository
2. Ensure the dataset file `netflix_titles.csv` is placed in the project directory
3. Run the script using:

   ```bash
   python Netflix_analysis.py
   ```

### 📌 Conclusion

This project demonstrates the use of Python for data analysis and visualization to extract actionable insights from real-world datasets. It highlights key trends in Netflix content and showcases the effectiveness of exploratory data analysis in understanding large datasets.
