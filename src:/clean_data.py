import pandas as pd
from pathlib import Path

# Load the dataset
BASE_DIR = Path(__file__).resolve().parent.parent
df = pd.read_csv(BASE_DIR / 'data' / 'Dataset.csv')

# Quick look
print(df.shape)
print(df.info())
print(df.head())

# 1. Check missing values and duplicates
print(df.isnull().sum())
print("Duplicate rows:", df.duplicated().sum())

# 2. Handle 'Not Given' as missing values
df['director'] = df['director'].replace('Not Given', pd.NA)
df['country'] = df['country'].replace('Not Given', pd.NA)

# 3. Convert date_added to proper datetime
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')

# 4. Split duration into number + unit (Movies = min, TV Shows = Seasons)
df['duration_num'] = df['duration'].str.extract('(\d+)').astype(float)
df['duration_type'] = df['duration'].apply(lambda x: 'min' if 'min' in str(x) else 'Season(s)')

# 5. Extract year and month from date_added for later trend analysis
df['year_added'] = df['date_added'].dt.year
df['month_added'] = df['date_added'].dt.month

# Save the cleaned dataset
df.to_csv(BASE_DIR / 'data' / 'Netflix_cleaned.csv', index=False)
print("Cleaned dataset saved!")