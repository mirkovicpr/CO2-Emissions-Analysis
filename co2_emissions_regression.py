#Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

#Load data
df = pd.read_csv("CO2 Emissions_Canada.csv")


print(df.shape)
print(df.dtypes)
print(df.columns)
print(df.head())
# print(df.info())
# print(df.describe())

df.columns = ["make", "model", "vehicle_class", "engine_size", "cylinders", "transmission", "fuel_type", "fuel_city", "fuel_hwy", "fuel_comb", "fuel_comb_mpg", "co2"]
print(df.head())

for col in ["make", "model", "vehicle_class", "transmission", "fuel_type"]:
    print(col, "->", df[col].nunique(), "jedinstvenih vrednosti")

print(df["fuel_type"].value_counts())
print(df["transmission"].value_counts())