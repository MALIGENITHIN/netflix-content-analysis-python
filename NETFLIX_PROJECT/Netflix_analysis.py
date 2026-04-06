import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("netflix_titles.csv")

# ================== MOVIES VS TV ==================
print(df['type'].value_counts())

sns.countplot(x='type', data=df)
plt.title("Movies vs TV Shows")
plt.show()
plt.clf()

# ================== COUNTRY ANALYSIS ==================
df['country'] = df['country'].fillna("Unknown")

countries = df['country'].str.split(',').explode()
countries = countries.str.strip()

print(countries.value_counts().head(10))

countries.value_counts().head(10).plot(kind='bar')
plt.title("Top 10 Countries Producing Netflix Content")
plt.xticks(rotation=45)
plt.show()
plt.clf()


# ================== YEAR ANALYSIS ==================
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
df['year_added'] = df['date_added'].dt.year

year_counts = df['year_added'].value_counts().sort_index()

print(year_counts)

year_counts.plot(kind='line')
plt.title("Content Added Over Years")
plt.xlabel("Year")
plt.ylabel("Count")
plt.show()
plt.clf()

# ================== GENRE ANALYSIS ==================
genres = df['listed_in'].str.split(',').explode()
genres = genres.str.strip()

print(genres.value_counts().head(10))

genres.value_counts().head(10).plot(kind='bar')
plt.title("Top Genres on Netflix")
plt.xticks(rotation=45)
plt.show()
plt.clf()
# ================== RATING ANALYSIS ==================

print(df['rating'].value_counts().head(10))

df['rating'].value_counts().head(10).plot(kind='bar')
plt.title("Top Ratings on Netflix")
plt.xticks(rotation=45)
plt.show()
plt.clf()
#  py -3.7 Netflix_analysis.py to run the code in my laptop

