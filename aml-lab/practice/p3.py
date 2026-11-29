from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import AdaBoostClassifier
from sklearn.metrics import accuracy_score
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split

data = pd.read_csv(r"D:\msis-labs\msis-labs\aml-lab\projects\data\mushrooms.csv")

x = data.drop(columns=['class'])

for label in x.columns:
    x[label] = LabelEncoder().fit_transform(x[label])

y = LabelEncoder().fit_transform(data['class'])

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.25, random_state=67)

dt = DecisionTreeClassifier(criterion='entropy', max_depth=1, random_state=67)
ada = AdaBoostClassifier(estimator=dt, n_estimators=50, random_state=67)
boostmodel = ada.fit(x_train, y_train)
y_pred = boostmodel.predict(x_test)

print("Accuracy: ", accuracy_score(y_test, y_pred))