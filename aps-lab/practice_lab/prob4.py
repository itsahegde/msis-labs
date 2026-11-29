from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score, precision_score, recall_score, confusion_matrix, f1_score, roc_auc_score, RocCurveDisplay
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = load_breast_cancer()
x = data.data
y = data.target
x = pd.DataFrame(data.data, columns=data.feature_names)
y = pd.Series((data.target==0).astype(int), name="malignant")

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.3, random_state=42, stratify=y)

pipeline = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
pipeline.fit(x_train, y_train)
y_pred = pipeline.predict(x_test)

cm = confusion_matrix(y_test, y_pred)
print(cm)

accuracy = accuracy_score(y_test, y_pred)
print(round(accuracy, 2))

recall = recall_score(y_test, y_pred)
print(round(recall, 2))

roc_auc_sc = roc_auc_score(y_test, y_pred)
print(round(roc_auc_sc, 2))

RocCurveDisplay.from_estimator(pipeline, x_test, y_test)
plt.show()
