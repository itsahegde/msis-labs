import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(seed=42)
pop_mean = 0
pop_stddev = 2
pop_size = 10000

data1 = rng.normal(loc=pop_mean, scale=pop_stddev, size=pop_size)
data = rng.normal(loc=pop_mean+10, scale=pop_stddev+10, size=pop_size)

#plt.boxplot([data1, data2], vert=False)
plt.show()

print(data[:10])

print(f"Mean of population: Mean={round(np.mean(data), 2)}")
print(f"Stddev of population: Std dev={round(np.std(data), 2)}")

sample_size = 30
print("Sampling without replacement")
sample = rng.choice(data, size=sample_size, replace=False)
print(f"Mean of sample: Mean={round(np.mean(sample), 2)}")
print(f"Std dev of population: Std dev={round(np.std(data), 2)}")

sample_size = 30
print("Sampling with replacement")
sample = rng.choice(data, size=sample_size, replace=True)
print(f"Mean of sample: Mean={round(np.mean(sample), 2)}")
print(f"Std dev of population: Std dev={round(np.std(data), 2)}")