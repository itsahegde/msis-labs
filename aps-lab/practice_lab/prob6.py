import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from scipy.stats import norm
import numpy as np

input_file = f"D:/msis-labs/msis-labs/aps-lab/datasets/food-texture.csv"

df =  pd.read_csv(input_file)
df.info()

corr_matrix = df.corr(numeric_only=True)

sns.heatmap(
    corr_matrix,
    annot=True,
    cmap="coolwarm",
    vmin=-1,
    vmax=1
)
#plt.show()

col1 = df['Oil']
mean1 = np.mean(col1)
stddev1 = np.std(col1)

plt.figure(figsize=(8, 5))
plt.hist(col1, bins=10, density=True)

x = np.linspace(min(col1), max(col1), 100)
y = norm.pdf(x, mean1, stddev1)

plt.plot(x, y)
plt.show()