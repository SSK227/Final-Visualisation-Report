
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("cricket_data.csv")
df["Runs_Scored"] = pd.to_numeric(df["Runs_Scored"], errors='coerce')
df["Batting_Average"] = pd.to_numeric(df["Batting_Average"], errors='coerce')
df["Batting_Strike_Rate"] = pd.to_numeric(df["Batting_Strike_Rate"], errors='coerce')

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
plt.close()

# Plot 2: Batting Average over Time
plt.figure(figsize=(8, 5))
sns.lineplot(data=df, x="Year", y="Batting_Average", marker="o", color='green')
plt.title("Batting Average by Year")
plt.ylabel("Average")
plt.xlabel("Year")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("plot2_batting_average.png")
plt.close()

# Plot 3: Strike Rate Trends
plt.figure(figsize=(8, 5))
sns.lineplot(data=df, x="Year", y="Batting_Strike_Rate", marker="s", color='orange')
plt.title("Strike Rate by Year")
plt.ylabel("Strike Rate")
plt.xlabel("Year")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("plot3_strike_rate.png")
plt.close()
