# ============================================
# TASK 2: UNEMPLOYMENT ANALYSIS WITH PYTHON
# ============================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ============================================
# 1. LOAD DATASET
# ============================================

df = pd.read_csv("Unemployment in India.csv")

print("Dataset Loaded Successfully!")
print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

# ============================================
# 2. CLEAN COLUMN NAMES
# ============================================

df.columns = df.columns.str.strip()

print("\nColumn Names:")
print(df.columns.tolist())

# ============================================
# 3. DATA CLEANING
# ============================================

# Remove missing values
df = df.dropna()

# Convert Date column
df["Date"] = pd.to_datetime(
    df["Date"],
    dayfirst=True,
    errors="coerce"
)

# Remove rows with invalid dates
df = df.dropna(subset=["Date"])

# Sort by date
df = df.sort_values("Date")

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# ============================================
# 4. BASIC INFORMATION
# ============================================

print("\nDataset Information:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

# ============================================
# 5. GRAPH 1
# OVERALL UNEMPLOYMENT TREND
# ============================================

plt.figure(figsize=(12, 6))

sns.lineplot(
    data=df,
    x="Date",
    y="Estimated Unemployment Rate (%)"
)

plt.title("Unemployment Rate in India Over Time")
plt.xlabel("Date")
plt.ylabel("Unemployment Rate (%)")
plt.xticks(rotation=45)
plt.grid(True)

plt.tight_layout()

plt.savefig(
    "1_Unemployment_Trend.png",
    dpi=300
)

plt.show()

# ============================================
# 6. GRAPH 2
# COVID-19 IMPACT
# ============================================

covid_data = df[
    df["Date"] >= "2020-03-01"
]

plt.figure(figsize=(12, 6))

sns.lineplot(
    data=covid_data,
    x="Date",
    y="Estimated Unemployment Rate (%)",
    marker="o"
)

plt.title("Impact of COVID-19 on Unemployment Rate")
plt.xlabel("Date")
plt.ylabel("Unemployment Rate (%)")
plt.xticks(rotation=45)
plt.grid(True)

# Mark COVID period
plt.axvline(
    pd.Timestamp("2020-03-01"),
    linestyle="--",
    label="COVID-19 Period"
)

plt.legend()

plt.tight_layout()

plt.savefig(
    "2_COVID_Impact.png",
    dpi=300
)

plt.show()

# ============================================
# 7. GRAPH 3
# STATE / REGION WISE UNEMPLOYMENT
# ============================================

region_avg = (
    df.groupby("Region")
    ["Estimated Unemployment Rate (%)"]
    .mean()
    .sort_values(ascending=False)
)

plt.figure(figsize=(12, 8))

region_avg.plot(kind="bar")

plt.title("Average Unemployment Rate by Region")
plt.xlabel("Region")
plt.ylabel("Average Unemployment Rate (%)")
plt.xticks(rotation=90)
plt.grid(axis="y")

plt.tight_layout()

plt.savefig(
    "3_Region_Unemployment.png",
    dpi=300
)

plt.show()

# ============================================
# 8. GRAPH 4
# MONTHLY / SEASONAL TREND
# ============================================

df["Month"] = df["Date"].dt.month

monthly_avg = (
    df.groupby("Month")
    ["Estimated Unemployment Rate (%)"]
    .mean()
)

plt.figure(figsize=(10, 6))

monthly_avg.plot(
    kind="line",
    marker="o"
)

plt.title("Monthly Average Unemployment Rate")
plt.xlabel("Month")
plt.ylabel("Average Unemployment Rate (%)")
plt.xticks(range(1, 13))
plt.grid(True)

plt.tight_layout()

plt.savefig(
    "4_Monthly_Trend.png",
    dpi=300
)

plt.show()

# ============================================
# 9. GRAPH 5
# URBAN VS RURAL
# ============================================

area_avg = (
    df.groupby("Area")
    ["Estimated Unemployment Rate (%)"]
    .mean()
)

plt.figure(figsize=(7, 5))

area_avg.plot(
    kind="bar"
)

plt.title("Urban vs Rural Unemployment Rate")
plt.xlabel("Area")
plt.ylabel("Average Unemployment Rate (%)")
plt.xticks(rotation=0)
plt.grid(axis="y")

plt.tight_layout()

plt.savefig(
    "5_Urban_vs_Rural.png",
    dpi=300
)

plt.show()

# ============================================
# 10. HIGHEST UNEMPLOYMENT RATE
# ============================================

highest = df.loc[
    df["Estimated Unemployment Rate (%)"].idxmax()
]

print("\n====================================")
print("HIGHEST UNEMPLOYMENT RATE")
print("====================================")

print("Region:", highest["Region"])
print("Date:", highest["Date"])
print(
    "Unemployment Rate:",
    highest["Estimated Unemployment Rate (%)"],
    "%"
)

# ============================================
# 11. LOWEST UNEMPLOYMENT RATE
# ============================================

lowest = df.loc[
    df["Estimated Unemployment Rate (%)"].idxmin()
]

print("\n====================================")
print("LOWEST UNEMPLOYMENT RATE")
print("====================================")

print("Region:", lowest["Region"])
print("Date:", lowest["Date"])
print(
    "Unemployment Rate:",
    lowest["Estimated Unemployment Rate (%)"],
    "%"
)

# ============================================
# 12. COVID-19 ANALYSIS
# ============================================

before_covid = df[
    df["Date"] < "2020-03-01"
]["Estimated Unemployment Rate (%)"].mean()

during_covid = df[
    df["Date"] >= "2020-03-01"
]["Estimated Unemployment Rate (%)"].mean()

print("\n====================================")
print("COVID-19 ANALYSIS")
print("====================================")

print(
    "Average Unemployment Before COVID:",
    round(before_covid, 2),
    "%"
)

print(
    "Average Unemployment During COVID:",
    round(during_covid, 2),
    "%"
)

print(
    "Increase:",
    round(during_covid - before_covid, 2),
    "percentage points"
)

# ============================================
# 13. FINAL
# ============================================

print("\n====================================")
print("ANALYSIS COMPLETED SUCCESSFULLY!")
print("====================================")

print("""
Graphs created:

1. 1_Unemployment_Trend.png
2. 2_COVID_Impact.png
3. 3_Region_Unemployment.png
4. 4_Monthly_Trend.png
5. 5_Urban_vs_Rural.png
""")