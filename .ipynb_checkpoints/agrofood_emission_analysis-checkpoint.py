
# Agrofood CO2 Emissions Analysis - Shiva Krishna Srirama Dasu (ID: 24067206)

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("Agrofood_co2_emission.csv")

# Clean column names
df.columns = df.columns.str.strip()

# Convert Year to int (if needed)
df['Year'] = df['Year'].astype(int)

# Grouped data to show trends over time
df_yearly = df.groupby('Year').sum(numeric_only=True)

# Plot 1: Emission Trend Over Time
plt.figure(figsize=(10, 6))
df_yearly['Total_emissions'] = df_yearly.sum(axis=1)
df_yearly['Total_emissions'].plot()
plt.title("Global Agrofood CO₂ Emissions Over Time")
plt.xlabel("Year")
plt.ylabel("Total CO₂ Emissions (MtCO₂eq)")
plt.grid(True)
plt.tight_layout()
plt.savefig("emission_trend_over_time.png")
plt.close()

# Plot 2: Top 5 countries by food household consumption emissions (latest year)
latest_year = df['Year'].max()
top_countries = df[df['Year'] == latest_year].groupby('Country')['Food household consumption'].sum().nlargest(5)

plt.figure(figsize=(10, 6))
sns.barplot(x=top_countries.values, y=top_countries.index, palette='viridis')
plt.title("Top Countries by Household Food Emissions (2018)")
plt.xlabel("CO₂ Emissions (MtCO₂eq)")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig("top_food_emission_countries.png")
plt.close()

# Plot 3: Correlation Heatmap of Emission Sources
emission_columns = df.select_dtypes(include='number').drop(columns=['Year']).columns
corr = df[emission_columns].corr()

plt.figure(figsize=(12, 10))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm")
plt.title("Correlation of Agrofood CO₂ Emission Sources")
plt.tight_layout()
plt.savefig("emission_correlation_heatmap.png")
plt.close()

# Summary statistics
summary_stats = df[emission_columns].describe().T[['mean', 'std', 'min', 'max']]
summary_stats.to_csv("summary_statistics_table.csv")
