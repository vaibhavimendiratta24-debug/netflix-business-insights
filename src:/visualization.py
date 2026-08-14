import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from pathlib import Path

# Project base directory
BASE_DIR = Path(__file__).resolve().parent.parent

# File paths
DATA_PATH = BASE_DIR / 'data' / 'Netflix_cleaned.csv'
VISUALIZATION_DIR = BASE_DIR / 'visualizations'
DASHBOARD_DIR = BASE_DIR / 'dashboard'

# Make sure output folders exist
VISUALIZATION_DIR.mkdir(exist_ok=True)
DASHBOARD_DIR.mkdir(exist_ok=True)

# Load the cleaned data
df = pd.read_csv(DATA_PATH)

# --------------------------------------------------
# 1. Rating Distribution
# --------------------------------------------------
plt.figure(figsize=(10, 5))

sns.countplot(
    data=df,
    y='rating',
    order=df['rating'].value_counts().index
)

plt.title('Content Distribution by Rating')
plt.xlabel('Number of Titles')
plt.ylabel('Rating')
plt.tight_layout()

plt.savefig(
    VISUALIZATION_DIR / 'chart_rating_distribution.png'
)

plt.show()
plt.close()


# --------------------------------------------------
# 2. Movie Duration Distribution
# --------------------------------------------------
movies = df[df['type'] == 'Movie']

plt.figure(figsize=(10, 5))

sns.histplot(
    movies['duration_num'].dropna(),
    bins=30,
    kde=True
)

plt.title('Movie Duration Distribution (minutes)')
plt.xlabel('Duration (minutes)')
plt.ylabel('Number of Movies')
plt.tight_layout()

plt.savefig(
    VISUALIZATION_DIR / 'chart_movie_duration.png'
)

plt.show()
plt.close()


# --------------------------------------------------
# 3. Interactive Content Added Per Year by Type
# --------------------------------------------------
yearly_type = (
    df.groupby(['year_added', 'type'])
    .size()
    .reset_index(name='count')
)

fig = px.line(
    yearly_type,
    x='year_added',
    y='count',
    color='type',
    title='Content Added Per Year by Type',
    markers=True
)

fig.write_html(
    DASHBOARD_DIR / 'interactive_yearly_trend.html'
)

fig.show()


# --------------------------------------------------
# 4. Interactive Top Countries by Content Type
# --------------------------------------------------
top_10_countries = (
    df['country']
    .value_counts()
    .head(10)
    .index
)

country_type = df[
    df['country'].isin(top_10_countries)
]

fig2 = px.histogram(
    country_type,
    y='country',
    color='type',
    title='Top 10 Countries by Content Type',
    category_orders={
        'country': list(top_10_countries)
    }
)

fig2.write_html(
    DASHBOARD_DIR / 'interactive_country_breakdown.html'
)

fig2.show()


print("All visualizations saved successfully!")