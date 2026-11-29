import numpy as np
import pandas as pd

n = 10000

p_fraud = 0.08
p_genuine = 1 - p_fraud

p_flag_fraud = 0.85
p_flag_genuine = 0.10

fraud = np.random.choice(
    [0, 1],
    size = n,
    p = [p_fraud, p_genuine]
)

flag = []

for i in range(n):
    if fraud[i]==1:
        flag.append(np.random.choice([1, 0], p=[0.85, 0.15]))
    else:
        flag.append(np.random.choice([1, 0], p=[0.10, 0.90]))

flag = np.array(flag)

table = pd.crosstab(
    pd.Series(fraud, name="Actual"),
    pd.Series(flag, name="System Falg")
)

table.index = ["Genuine", "Fraudulent"]
table.columns = ["Not flagged", "Flagged"]

print("Confusion Table: ")
print(table)

sim_flagged = np.mean(flag==1)
sim_fraud_given_flag = np.sum((flag==1)&(fraud==1))/np.sum(flag==1)