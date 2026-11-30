#Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

#Load data
df = pd.read_csv("CO2 Emissions_Canada.csv")
print(df.shape)
df.head()