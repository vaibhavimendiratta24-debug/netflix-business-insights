import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report

# Project base directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load the cleaned data
df = pd.read_csv(BASE_DIR / 'data' / 'Netflix_cleaned.csv')

# Drop rows where country or rating is missing,
# since we're using them as features
df_model = df.dropna(subset=['country', 'rating']).copy()

# Pick a few simple features to predict 'type' (Movie vs TV Show)
features = ['country', 'rating', 'release_year']
X = df_model[features].copy()
y = df_model['type']

# Convert text columns (country, rating) into numbers
# using LabelEncoder
le_country = LabelEncoder()
le_rating = LabelEncoder()

X['country'] = le_country.fit_transform(X['country'])
X['rating'] = le_rating.fit_transform(X['rating'])

# Split into training (80%) and testing (20%) sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train a simple Decision Tree classifier
model = DecisionTreeClassifier(
    max_depth=5,
    random_state=42
)

model.fit(X_train, y_train)

# Make predictions on the test set
y_pred = model.predict(X_test)

# Evaluate the model
accuracy = accuracy_score(y_test, y_pred)

print(f"Model Accuracy: {accuracy:.2%}")
print()

print("Detailed report:")
print(classification_report(y_test, y_pred))

# Show which features mattered most
importance = pd.Series(
    model.feature_importances_,
    index=features
).sort_values(ascending=False)

print("Feature importance:")
print(importance)