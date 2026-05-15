python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1: Load the SAIDI Dataset
data_url = "https://example.com/SAIDI.csv"
df = pd.read_csv(data_url)

# Step 2: Inspect the dataset
print(df.head())

# Step 3: Data Cleaning
# Replace missing values with the median value
df.fillna(df.median(), inplace=True)

# Step 4: Filter data by year and region
year_filter = 2020
region_filter = "Abu Dhabi"
filtered_data = df[(df['Year'] == year_filter) & (df['Region'] == region_filter)]

# Step 5: Visualization - Time Series Plot
plt.figure(figsize=(12, 6))
sns.lineplot(data=df, x='Year', y='SAIDI', hue='Region', marker='o')
plt.title('SAIDI Over Time by Region')
plt.ylabel('SAIDI (minutes/customer)')
plt.xlabel('Year')
plt.legend(title='Region')
plt.grid(True)
plt.show()

# Step 6: Predictive Analysis (Simple Linear Regression)
from sklearn.linear_model import LinearRegression
import numpy as np

# Prepare data for regression
X = df[['Year']].values  # Independent variable
y = df['SAIDI'].values.reshape(-1, 1)  # Dependent variable

# Train the model
model = LinearRegression()
model.fit(X, y)

# Predict future SAIDI up to 2025
future_years = np.array(range(2023, 2026)).reshape(-1, 1)
future_predictions = model.predict(future_years)

# Display predictions
for year, prediction in zip(future_years.flatten(), future_predictions.flatten()):
    print(f"Year: {year}, Predicted SAIDI: {prediction:.2f} minutes")
