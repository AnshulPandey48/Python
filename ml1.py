"""
Problem statement
An ice-cream shop dataset is provided with columns: Flavor, Day of Week, Sales.
Task: Predict the Sales for the last record in the test split after training a model on the data.
Requirements:
Read the CSV from standard input.
One-hot encode the categorical columns Flavor and Day of Week.
Split the data into train and test sets with test_size = 0.33 and random_state = 42.
Train a Linear Regression model on the training set.
Predict Sales for X_test, take the prediction corresponding to the last row of X_test, round to the nearest integer, and print only that integer.
Do not standardize or normalize the data.
"""
import sys
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
raw_data = pd.read_csv(sys.stdin)
#one hot encodding is the technique used to convert categorical values into binary format
# 1 or 0 
x = pd.get_dummies(raw_data[['flavour', 'day of the week']]) # one hot ecodding enabled
#get_dumies convert categorical data into numerical dummy indicator variables
y = raw_data['sales']

#train test split
X_train , Y_train , X_test , Y_test = train_test_split(x,y,test_size=0.33 , random_state= 42)
# Random_state contols the shuffling of dataset in scikit-learn before applying the split
#setting random_state ensures that model can reproduce same result everytime
model = LinearRegression()
model.fit(X_train,X_test)

y_pred = model.predict(X_test)
print(int(round(y_pred[-1]))) 
