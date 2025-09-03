import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import urllib.request
import urllib.error

# Set professional plotting style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 7)

# URL for the dataset
url = '[https://raw.githubusercontent.com/owid/covid-19-data/master/public/data/owid-covid-data.csv](https://raw.githubusercontent.com/owid/covid-19-data/master/public/data/owid-covid-data.csv)'
file_name = 'owid-covid-data.csv'

# Try to load the dataset, handling potential errors
try:
    df = pd.read_csv(url)
    print("Dataset loaded successfully.")
except urllib.error.URLError as e:
    print(f"Error loading file from URL: {e.reason}")
    print("Attempting to load a local copy...")
    try:
        df = pd.read_csv(file_name)
        print("Local dataset loaded successfully.")
    except FileNotFoundError:
        print("Error: The local dataset file was not found.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")

# Display the first few rows to understand the data structure
print("\nFirst 5 rows of the dataset:")
print(df.head())

# Check data types and identify missing values
print("\nDataset Information:")
df.info()
# Create a line chart for new cases over time
plt.figure(figsize=(15, 8))
sns.lineplot(data=df_filtered[df_filtered['location'] != 'World'],
             x='date', y='new_cases_per_million', hue='location')
plt.title('Daily New COVID-19 Cases Per Million People Over Time')
plt.xlabel('Date')
plt.ylabel('New Cases Per Million')
plt.legend(title='Country')
plt.tight_layout()
plt.show()
# Get the latest data point for each location
latest_data = df_filtered.sort_values('date').drop_duplicates('location', keep='last')

# Create a bar plot for total cases and deaths per million
fig, axes = plt.subplots(1, 2, figsize=(18, 8))

sns.barplot(data=latest_data.sort_values('total_cases_per_million', ascending=False),
            x='total_cases_per_million', y='location', ax=axes[0])
axes[0].set_title('Total COVID-19 Cases Per Million')
axes[0].set_xlabel('Total Cases Per Million')
axes[0].set_ylabel('Country')

sns.barplot(data=latest_data.sort_values('total_deaths_per_million', ascending=False),
            x='total_deaths_per_million', y='location', ax=axes[1])
axes[1].set_title('Total COVID-19 Deaths Per Million')
axes[1].set_xlabel('Total Deaths Per Million')
axes[1].set_ylabel('') # Keep y-label clear

plt.tight_layout()
plt.show()
# Bar chart for vaccination coverage
plt.figure(figsize=(12, 7))
sns.barplot(data=latest_data.sort_values('people_vaccinated_per_hundred', ascending=False),
            x='people_vaccinated_per_hundred', y='location', palette='viridis')
plt.title('People Vaccinated Per Hundred (at least one dose)')
plt.xlabel('Vaccination Coverage (%)')
plt.ylabel('Country')
plt.show()
# Scatter plot for new cases vs. new deaths
plt.figure(figsize=(10, 8))
sns.scatterplot(data=df_filtered[df_filtered['location'] == 'United States'],
                x='new_cases', y='new_deaths', alpha=0.6, color='darkred')
plt.title('New Cases vs. New Deaths in the United States')
plt.xlabel('New Cases')
plt.ylabel('New Deaths')
plt.tight_layout()
plt.show()
# Calculate a simple fatality ratio for each country
latest_data['fatality_ratio'] = (latest_data['total_deaths'] / latest_data['total_cases']) * 100

print("\nCalculated Fatality Ratio (%) for Selected Countries:")
print(latest_data[['location', 'fatality_ratio']].dropna().sort_values('fatality_ratio', ascending=False))