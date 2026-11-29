import numpy as np
import pandas as pd
import math
import matplotlib.pyplot as plt

n = 12
minutes = 20000
p = 0.20

x = np.random.binomial(n, p, minutes)

values = np.arange(0, n+1)

emp_pmf = []

for i in values:
    prob = np.sum(x==i)/minutes
    emp_pmf.append(prob)

theo_pmf = []

for i in values:
    prob = (math.comb(n, i)*(p**i)*((1-p)**(n-i)))
    theo_pmf.append(prob)

pmf_table = pd.DataFrame({
    "Number of failures": values,
    "Empirical PMF": emp_pmf,
    "Theoretical PMF": theo_pmf
})

print("PMF Table")
print(pmf_table.round(4))

plt.figure(figsize=(9, 5))

plt.bar(values - 0.2, emp_pmf, width = 0.4, label="Empirical PMF")
plt.bar(values + 0.2, theo_pmf, width=0.4, label="Theoretical PMF")

plt.show()

