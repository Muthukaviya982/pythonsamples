import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load CSV
data = pd.read_csv('weather_data.csv')

# Explore data
print("First 5 rows:\n", data.head())
print("\nSummary statistics:\n", data.describe())

# Basic Analysis
print("\nAverage Temperature:", data['Temperature'].mean())
print("Max Temperature:", data['Temperature'].max())
print("Min Temperature:", data['Temperature'].min())

# Line plot: Temperature over time
plt.figure(figsize=(10,5))
plt.plot(data['Date'], data['Temperature'], marker='o', color='orange')
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.title('Temperature Over Time')
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()

# Histogram: Temperature distribution
plt.figure(figsize=(8,5))
plt.hist(data['Temperature'], bins=7, color='skyblue', edgecolor='black')
plt.xlabel('Temperature (°C)')
plt.ylabel('Frequency')
plt.title('Temperature Distribution')
plt.grid(axis='y')
plt.show()

# Scatter plot: Temperature vs Humidity
plt.figure(figsize=(8,5))
plt.scatter(data['Temperature'], data['Humidity'], color='green')
plt.xlabel('Temperature (°C)')
plt.ylabel('Humidity (%)')
plt.title('Temperature vs Humidity')
plt.grid(True)
plt.show()

# Correlation matrix
print("\nCorrelation matrix:\n", data.corr())
