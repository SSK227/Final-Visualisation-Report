import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load and clean the dataset
df = pd.read_csv("cricket_data.csv")

# Quick overview of dataset
print("Dataset Overview:")
print(f"Total records: {len(df)}")
print(f"Columns: {list(df.columns)}")
print(df.head())

# Convert columns to numeric
df["Year"] = pd.to_numeric(df["Year"], errors='coerce')
df["Runs_Scored"] = pd.to_numeric(df["Runs_Scored"], errors='coerce')
df["Batting_Average"] = pd.to_numeric(df["Batting_Average"], errors='coerce')
df["Batting_Strike_Rate"] = pd.to_numeric(df["Batting_Strike_Rate"], errors='coerce')

# Filter data for Ruturaj Gaikwad's IPL career only (from 2019 onward)
df = df[df["Year"] >= 2019]

# Set seaborn style
sns.set(style="whitegrid")

# Plot 1: Runs per Year
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="Year", y="Runs_Scored", color='royalblue')
plt.title("Runs Scored by Year")
plt.ylabel("Runs")
plt.xlabel("Year")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("plot1_runs_per_year.png")
plt.show()
plt.close()

# Plot 2: Batting Average and Rolling Average
# Compute 3-year rolling average to smooth performance trend
df['Rolling_Avg'] = df['Batting_Average'].rolling(window=3).mean()
plt.figure(figsize=(8, 5))
sns.lineplot(data=df, x="Year", y="Rolling_Avg", marker="o", color='blue', label='3-Year Rolling Avg')
sns.lineplot(data=df, x="Year", y="Batting_Average", marker="o", color='green', label='Yearly Average')
plt.title("Batting Average and 3-Year Rolling Average")
plt.ylabel("Average")
plt.xlabel("Year")
plt.xticks(rotation=45)
plt.tight_layout()
plt.legend()
plt.savefig("plot2_batting_rolling_avg.png")
plt.show()
plt.close()

# Plot 3: Strike Rate Trends
plt.figure(figsize=(8, 5))
sns.lineplot(data=df, x="Year", y="Batting_Strike_Rate", marker='o', color='orange')
plt.title("Strike Rate by Year")
plt.ylabel("Strike Rate")
plt.xlabel("Year")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("plot3_strike_rate_line.png")
plt.show()
plt.close()
