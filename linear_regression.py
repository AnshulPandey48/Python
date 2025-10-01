import numpy as np
import pandas as pd
from sklearn.datasets import fetch_california_housing
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.model_selection import cross_val_score, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline

# Load data
df = fetch_california_housing()
dataset = pd.DataFrame(df.data, columns=df.feature_names)
dataset['Price'] = df.target

x = dataset.iloc[:, :-1]
y = dataset.iloc[:, -1]

# Linear Regression baseline
lin_reg = LinearRegression()
mse = cross_val_score(lin_reg, x, y, scoring='neg_mean_squared_error', cv=5)
print("Linear Regression Mean MSE:", np.mean(-mse))

# Ridge Regression with scaling + grid search
ridge_pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('ridge', Ridge())
])

params = {'ridge__alpha': [1e-3, 1e-2, 0.1, 1, 5, 10, 20, 50]}
ridge_reg = GridSearchCV(ridge_pipeline, params, scoring='neg_mean_squared_error', cv=5)
ridge_reg.fit(x, y)

print("Best alpha:", ridge_reg.best_params_)
print("Best CV Score (MSE):", -ridge_reg.best_score_)
