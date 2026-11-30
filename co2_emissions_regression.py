#Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

#Load data

df = pd.read_csv("CO2 Emissions_Canada.csv")

# print(df.shape)
# print(df.dtypes)
# print(df.columns)
# print(df.head())

#Explore dataset and rename columns

df.columns = ["make", "model", "vehicle_class", "engine_size", "cylinders", "transmission", "fuel_type", "fuel_city", "fuel_hwy", "fuel_comb", "fuel_comb_mpg", "co2"]
# print(df.head())

# for col in ["make", "model", "vehicle_class", "transmission", "fuel_type"]:
#     print(col, "->", df[col].nunique(), "jedinstvenih vrednosti")

# print(df["fuel_type"].value_counts())
# print(df["transmission"].value_counts())

# print(df.info())
# print(df.describe())

#EDA

print(df.isnull().sum())
print("Broj duplikata: ", df.duplicated().sum())

# fig, ax = plt.subplots(1, 2, figsize = (12, 3))
# sns.histplot(df["co2"], bins=40, kde=True, ax=ax[0])
# ax[0].set_title("Distribucija CO2 emisije")
# sns.boxenplot(x=df["co2"], ax = ax[1])
# ax[1].set_title("Boxplot CO2 emisije")
# plt.show()

# num_cols = ["engine_size", "cylinders", "fuel_city", "fuel_hwy", "fuel_comb", "fuel_comb_mpg"]
# df[num_cols].hist(bins=30, figsize=(14, 8))
# plt.tight_layout()
# plt.show()

plt.figure(figsize=(9, 7))
sns.heatmap(df.select_dtypes("number").corr(), annot=True, fmt=".2f", cmap="coolwarm")
plt.title("Korelacije numeričkih atributa")
plt.show()

plt.figure(figsize=(9, 6))
sns.scatterplot(data=df, x="fuel_comb", y="co2", hue="fuel_type", alpha=0.6)
plt.title("CO2 emisija vs kombinovana potrošnja")
plt.xlabel("Kombinovana potrošnja (L/100 km)")
plt.ylabel("CO2 (g/km)")
plt.show()

# fig, ax = plt.subplots(1, 2, figsize=(14, 5))
# sns.scatterplot(data=df, x="engine_size", y="co2", hue="fuel_type", alpha=0.5, ax=ax[0])
# ax[0].set_title("CO2 vs zapremina motora")
# sns.boxplot(data=df, x="cylinders", y="co2", ax=ax[1])
# ax[1].set_title("CO2 po broju cilindara")
# plt.show()

# order = df.groupby("vehicle_class")["co2"].median().sort_values().index
# plt.figure(figsize=(12, 5))
# sns.boxplot(data=df, x="vehicle_class", y="co2", order=order)
# plt.xticks(rotation=60, ha="right")
# plt.title("CO2 po klasi vozila")
# plt.show()

# plt.figure(figsize=(7, 4))
# sns.boxplot(data=df, x="fuel_type", y="co2")
# plt.title("CO2 po tipu goriva")
# plt.show()

for fuel, grupa in df.groupby("fuel_type"):
    if len(grupa) > 1:
        print(fuel, round(grupa["fuel_comb"].corr(grupa["co2"]), 4))