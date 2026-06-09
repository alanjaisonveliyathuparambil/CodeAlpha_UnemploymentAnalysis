import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("unemployment.csv")

print("First 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nStatistical Summary:")
print(df.describe())

# Graph 1: State-wise unemployment
avg_unemployment = df.groupby("Region")[" Estimated Unemployment Rate (%)"].mean()

plt.figure(figsize=(12, 6))
avg_unemployment.sort_values().plot(kind="bar")
plt.title("Average Unemployment Rate by Region")
plt.xlabel("Region")
plt.ylabel("Average Unemployment Rate (%)")
plt.xticks(rotation=90)
plt.tight_layout()
plt.show()

# Graph 2: COVID-19 unemployment trend
df[" Date"] = pd.to_datetime(df[" Date"], dayfirst=True)

monthly_unemployment = df.groupby(" Date")[" Estimated Unemployment Rate (%)"].mean()

plt.figure(figsize=(12, 6))
plt.plot(monthly_unemployment.index, monthly_unemployment.values, marker="o")
plt.title("Average Unemployment Rate Over Time")
plt.xlabel("Date")
plt.ylabel("Average Unemployment Rate (%)")
plt.grid(True)
plt.tight_layout()
plt.show()

# Graph 3: Geographical region unemployment
region_avg = df.groupby("Region.1")[" Estimated Unemployment Rate (%)"].mean()

plt.figure(figsize=(8, 5))
region_avg.plot(kind="bar")
plt.title("Average Unemployment Rate by Geographical Region")
plt.xlabel("Geographical Region")
plt.ylabel("Average Unemployment Rate (%)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()