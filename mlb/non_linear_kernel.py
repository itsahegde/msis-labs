import pandas as pd
import numpy as np
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

df1 = pd.read_csv(r'D:\msis-labs\msis-labs\mlb\datasets\Bank_data.csv')

x = df1.iloc[:, 3:13]
y = df1.iloc[:, -1]        

x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.25, random_state=67
)

num_cols = ['CreditScore', 'Age', 'Tenure', 'Balance',
            'NumOfProducts', 'EstimatedSalary']
cat_cols = ['Geography', 'Gender']

preprocess = ColumnTransformer(
    transformers=[
        ('num', StandardScaler(), num_cols),
        ('cat', OneHotEncoder(handle_unknown='ignore'), cat_cols),
    ],
    remainder='passthrough'   # keeps HasCrCard, IsActiveMember as-is
)

model = Pipeline(steps=[
    ('prep', preprocess),
    ('svm', SVC(kernel='rbf', C=1.0, gamma='scale'))
])

model.fit(x_train, y_train)
y_pred = model.predict(x_test)

print(f"Accuracy: {accuracy_score(y_test, y_pred):.4f}")
print(classification_report(y_test, y_pred, target_names=['Not Exited', 'Exited']))
print(f"Support vectors per class: {model.named_steps['svm'].n_support_}")