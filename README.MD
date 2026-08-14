# Netflix Business Insights Dashboard

## 📌 Project Overview

This project is an end-to-end Data Science project focused on analyzing Netflix content and generating meaningful business insights.

The project combines:

- Data Cleaning
- Exploratory Data Analysis (EDA)
- Data Visualization
- Machine Learning
- Interactive Dashboards
- Business Insights
- Professional Reporting

The goal is to understand Netflix's content library, identify important trends, and use machine learning to predict whether a title is a **Movie or TV Show**.

---

## 🎯 Objectives

The main objectives of this project are:

1. Clean and preprocess the Netflix dataset.
2. Perform exploratory data analysis.
3. Analyze Netflix content by type, country, genre, rating, and year.
4. Create informative static visualizations.
5. Develop interactive dashboards.
6. Build a Machine Learning classification model.
7. Evaluate model performance.
8. Identify important features influencing predictions.
9. Generate business-oriented insights and recommendations.

---

## 📂 Project Structure

```text
Task-6-Netflix-Business-Insights/
│
├── data/
│   ├── Dataset.csv
│   └── Netflix_cleaned.csv
│
├── src/
│   ├── clean_data.py
│   ├── eda.py
│   ├── model.py
│   └── visualization.py
│
├── visualizations/
│   ├── chart_top_countries.png
│   ├── chart_top_genres.png
│   ├── chart_type_split.png
│   ├── chart_yearly_trend.png
│   ├── chart_rating_distribution.png
│   └── chart_movie_duration.png
│
├── dashboard/
│   ├── interactive_yearly_trend.html
│   └── interactive_country_breakdown.html
│
├── report/
│   └── Task6_Netflix_Business_Insights_Report.docx
│
└── README.md


echnologies Used
Python
Pandas – Data manipulation and analysis
Matplotlib – Data visualization
Seaborn – Statistical visualization
Plotly – Interactive visualizations
Scikit-learn – Machine Learning
Jupyter / VS Code – Development environment
🔄 Project Workflow
1. Data Cleaning
The raw Netflix dataset was cleaned and prepared for analysis.
The preprocessing includes:
Checking missing values
Checking duplicate records
Handling missing values
Converting date_added into datetime format
Extracting numeric duration
Identifying duration type
Extracting year and month from the date added
The cleaned dataset is saved as:
data/Netflix_cleaned.csv
2. Exploratory Data Analysis
The dataset was analyzed to understand:
Movie vs TV Show distribution
Top countries producing Netflix content
Content added over the years
Most common genres
Rating distribution
3. Data Visualizations
The project includes static visualizations for:
Movies vs TV Shows
Top 10 countries
Top 10 genres
Content added per year
Rating distribution
Movie duration distribution
All static charts are available in:
visualizations/
4. Interactive Dashboard
Interactive Plotly visualizations were created to make the analysis easier to explore.
The dashboard includes:
Content added per year by type
Top countries by content type
Interactive HTML files are available in:
dashboard/
🤖 Machine Learning
A Decision Tree Classifier was developed to predict whether Netflix content is a:
Movie
TV Show
Features Used
The model uses:
country
rating
release_year
Categorical variables were converted into numerical values using LabelEncoder.
The dataset was divided into:
80% Training Data
20% Testing Data
A Decision Tree Classifier with a maximum depth of 5 was used.
📊 Model Performance
The model achieved an accuracy of:
74.19%
Classification results:
Class	Precision	Recall	F1-Score
Movie	0.76	0.93	0.83
TV Show	0.64	0.31	0.41
The model's weighted F1-score was approximately 0.71.
🔍 Feature Importance
The Decision Tree identified the following feature importance:
Feature	Importance
Rating	0.5135
Country	0.3699
Release Year	0.1166
The results indicate that rating was the most influential feature among the selected variables, followed by country and release year.
💡 Business Insights
The analysis can help understand Netflix's content strategy by examining:
The balance between Movies and TV Shows
Countries contributing the most content
Popular content genres
Changes in content additions over time
Distribution of content ratings
Typical movie durations
These insights can support decisions related to content acquisition, regional content strategy, and audience targeting.
📈 Key Outcomes
This project demonstrates an end-to-end Data Science workflow:
Raw Data → Data Cleaning → EDA → Visualization → Machine Learning → Interactive Dashboard → Business Insights
📄 Project Report
A detailed project report containing the analysis, findings, visualizations, and business insights is available in:
report/Task6_Netflix_Business_Insights_Report.docx
▶️ How to Run the Project
1. Clone the repository
git clone <YOUR-GITHUB-REPOSITORY-URL>
2. Navigate to the project
cd Task-6-Netflix-Business-Insights
3. Create a virtual environment
python3 -m venv .venv
4. Activate the virtual environment
Mac/Linux:
source .venv/bin/activate
Windows:
.venv\Scripts\activate
5. Install required libraries
pip install pandas matplotlib seaborn plotly scikit-learn
6. Run data cleaning
python3 src/clean_data.py
7. Run exploratory analysis
python3 src/eda.py
8. Run the machine learning model
python3 src/model.py
9. Generate visualizations and dashboards
python3 src/visualization.py
👩‍💻 Author
Vaibhavi Mendiratta
BCA | Data Science & Analytics
⭐ Project Highlights
End-to-end Data Science workflow
Exploratory Data Analysis
Machine Learning classification
Decision Tree model
Interactive Plotly dashboards
Business-oriented insights
Professional project report