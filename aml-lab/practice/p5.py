from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import LabelEncoder, OneHotEncoder, StandardScaler
from sklearn.model_selection import train_test_split
import pandas as pd
from sklearn.metrics import accuracy_score
from sklearn.naive_bayes import GaussianNB

df = pd.read_csv(r"D:\msis-labs\msis-labs\aml-lab\projects\data\mushrooms.csv")
x = df.iloc[:, 1:]
y = df['class']

y = LabelEncoder().fit_transform(y)

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.3, random_state=67, stratify=y)

enc = OneHotEncoder()
x_train = enc.fit_transform(x_train)
x_test = enc.transform(x_test)

sc = StandardScaler()
x_train = sc.fit_transform(x_train)
x_test = sc.transform(x_test)


l1_logreg = LogisticRegression(penalty='l1', C=1, solver='liblinear', random_state=67, max_iter=1000)
l1_logreg.fit(x_train, y_train)
y_predsl1log = l1_logreg.predict(x_test)
acc1 = accuracy_score(y_test, y_predsl1log)

l2_logreg = LogisticRegression(penalty='l2', C=1, solver='lbfgs', random_state=67, max_iter=1000)
l2_logreg.fit(x_train, y_train)
y_predsl2log = l2_logreg.predict(x_test)
acc2 = accuracy_score(y_test, y_predsl2log)

gnb = GaussianNB()
gnb.fit(x_train, y_train)
y_predgnb = gnb.predict(x_test)
accgnb = accuracy_score(y_test, y_predgnb)

print(acc1, acc2, accgnb)
