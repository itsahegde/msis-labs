import pandas as pd
from sklearn.decomposition import PCA
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

data = pd.read_csv(r"D:\msis-labs\msis-labs\aml-lab\projects\data\Wine.csv")
x = data.iloc[:, 0:13].values
y = data.iloc[:, 13].values

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.3, random_state=67)
sc = StandardScaler()
x_train = sc.fit_transform(x_train)
x_test = sc.transform(x_test)

pca = PCA(n_components=2)
x_train = pca.fit_transform(x_train)
x_test = pca.transform(x_test)
print(pca.explained_variance_ratio_)
print(pca.explained_variance_)
