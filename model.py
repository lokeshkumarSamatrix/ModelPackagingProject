# importing all the necessary library
import mlflow
import mlflow.sklearn
from sklearn.model_selection import train_test_split
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
import pandas as pd
import numpy as np

# loading the dataset
data=load_breast_cancer()
# convert the dataset feature into a pandas dataframe for easier data manipulation
X=pd.DataFrame(data.data,columns=data.feature_names)
y=data.target

# split data 
X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=42)

# train the model
model=RandomForestClassifier(n_estimators=100,random_state=42)
model.fit(X_train,y_train)

# Save the trained model
mlflow.sklearn.save_model(sk_model=model,path="model_rf")

print("Model saved successfully using MLFlow")


