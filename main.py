import pandas as pd
import numpy as np
import seaborn as sns

df = pd.read_csv("Penguins Data.csv")
print(df.head(20))

df.isnull().sum()

df.isnull().any()

df.fillna(method='ffill')