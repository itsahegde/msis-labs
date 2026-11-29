import numpy as np
from statistics import mean, median, mode

np.random.seed(42)
data = np.random.randint(200, 1000, size=400).tolist()

print(f"data_mean = {mean(data)}")
print(f"data median = {median(data)}")
print(f"data mode = {mode(data)}")

data_range = max(data) - min(data)
variance = np.var(data)
stddev = np.std(data)

print(f"Data range = {data_range}")
print(f"Variance = {variance}")
print(f"Std dev = {stddev}")

q1, q3 = np.percentile(data, [25, 75])
iqr = q3 - q1

print(f"Q1 = {q1}, Q3 = {q3}")
print(f"IQR = {iqr}")
