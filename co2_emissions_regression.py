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

#Heatmap
# plt.figure(figsize=(9, 7))
# sns.heatmap(df.select_dtypes("number").corr(), annot=True, fmt=".2f", cmap="coolwarm")
# plt.title("Korelacije numeričkih atributa")
# plt.show()

# plt.figure(figsize=(9, 6))
# sns.scatterplot(data=df, x="fuel_comb", y="co2", hue="fuel_type", alpha=0.6)
# plt.title("CO2 emisija vs kombinovana potrošnja")
# plt.xlabel("Kombinovana potrošnja (L/100 km)")
# plt.ylabel("CO2 (g/km)")
# plt.show()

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

#Clean data

#Drop duplicates
print("Pocetno: ", df.shape)
df = df.drop_duplicates().reset_index(drop=True)
print("Posle uklanjanja duplikata: ", df.shape)

#Drop fuel type gas(N)
df = df[df["fuel_type"] != "N"].reset_index(drop=True)
print("Posle uklanjanja N: ", df.shape)

#Drop unsed columns 
df = df.drop(columns=["model","fuel_comb_mpg"])

trans = df["transmission"].str.extract(r"^([A-Z]+)(\d*)$")
df["trans_type"] = trans[0]
df["gears"] = pd.to_numeric(trans[1], errors="coerce")

# provera
# print(df[["transmission", "trans_type", "gears"]]
#       .drop_duplicates().sort_values("transmission").to_string())
# print("Neuspelo parsiranje tipa:", df["trans_type"].isnull().sum())
# print("Bez broja brzina:", df["gears"].isnull().sum())

df["gears"] = df["gears"].fillna(0)
df = df.drop(columns="transmission")

# print(df["make"].value_counts())

y = df["co2"]

cat_cols = ["make", "vehicle_class", "fuel_type", "trans_type"]
num_cols_B = ["engine_size", "cylinders", "gears"]           # scenario B: samo karakteristike vozila
num_cols_A = num_cols_B + ["fuel_comb"]                       # scenario A: + potrošnja

X_A = df[num_cols_A + cat_cols]
X_B = df[num_cols_B + cat_cols]

print(X_A.shape, X_B.shape)

#Train and test
from sklearn.model_selection import train_test_split

train_idx , test_idx = train_test_split(df.index, test_size=0.10, random_state=42, stratify=df["fuel_type"])
X_A_train, X_A_test = X_A.loc[train_idx], X_A.loc[test_idx]
X_B_train, X_B_test = X_B.loc[train_idx], X_B.loc[test_idx]
y_train, y_test = y.loc[train_idx], y.loc[test_idx]

print("Trening:", len(train_idx), " Test:", len(test_idx))

print(pd.DataFrame({
    "cela baza": df["fuel_type"].value_counts(normalize=True),
    "trening": df.loc[train_idx, "fuel_type"].value_counts(normalize=True),
    "test": df.loc[test_idx, "fuel_type"].value_counts(normalize=True)
}).round(3))

print(pd.DataFrame({"trening": y_train.describe(), "test": y_test.describe()}).round(1))