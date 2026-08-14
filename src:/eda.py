import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns

# Project base directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load the cleaned data
df = pd.read_csv(BASE_DIR / 'data' / 'Netflix_cleaned.csv')

# 1. Movie vs TV Show split
print("Type distribution:")
print(df['type'].value_counts())
print()

# 2. Top 10 countries producing content
print("Top 10 countries:")
print(df['country'].value_counts().head(10))
print()

# 3. Content added per year
print("Content added per year:")
print(df['year_added'].value_counts().sort_index())
print()

# 4. Genres — listed_in is comma-separated, so split it out
all_genres = df['listed_in'].dropna().str.split(', ').explode()
print("Top 10 genres:")
print(all_genres.value_counts().head(10))
print()

# 5. Rating distribution
print("Rating distribution:")
print(df['rating'].value_counts())
print()

# --------------------------------------------------
# Visualizations
# --------------------------------------------------

# Movie vs TV Show
sns.countplot(data=df, x='type')
plt.title('Movies vs TV Shows')
plt.xlabel('Type')
plt.ylabel('Number of Titles')
plt.savefig(BASE_DIR / 'visualizations' / 'chart_type_split.png')
plt.show()
plt.close()

# Top 10 countries
top_countries = df['country'].value_counts().head(10)
sns.barplot(x=top_countries.values, y=top_countries.index)
plt.title('Top 10 Countries by Content Count')
plt.xlabel('Number of Titles')
plt.ylabel('Country')
plt.savefig(BASE_DIR / 'visualizations' / 'chart_top_countries.png')
plt.show()
plt.close()

# Content added per year
df['year_added'].value_counts().sort_index().plot(kind='line', marker='o')
plt.title('Content Added Per Year')
plt.xlabel('Year')
plt.ylabel('Number of Titles')
plt.savefig(BASE_DIR / 'visualizations' / 'chart_yearly_trend.png')
plt.show()
plt.close()

# Top genres
top_genres = all_genres.value_counts().head(10)
sns.barplot(x=top_genres.values, y=top_genres.index)
plt.title('Top 10 Genres')
plt.xlabel('Number of Titles')
plt.ylabel('Genre')
plt.savefig(BASE_DIR / 'visualizations' / 'chart_top_genres.png')
plt.show()
plt.close()

print("EDA and visualizations completed successfully!")