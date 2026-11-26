"""
Practical Assignment 3: Performance Evaluation of Regression Model
Part A - Linear / Ridge / Lasso Regression on the Diabetes dataset
Part B - Gradient Descent implemented manually for Linear Regression

Name: Haider Shikalgar
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.linear_model import LinearRegression, Ridge, Lasso

data = load_diabetes(as_frame=True)
df = data.frame

X = df.drop("target", axis=1).values
y = df["target"].values

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

scaler = StandardScaler().fit(X_train)
X_train_s = scaler.transform(X_train)
X_test_s = scaler.transform(X_test)

# ---------------- Part A: Regression models ----------------
models = {
    "Linear Regression": LinearRegression(),
    "Ridge Regression": Ridge(alpha=1.0),
    "Lasso Regression": Lasso(alpha=0.01, max_iter=5000)
}

results = []

for name, model in models.items():
    model.fit(X_train_s, y_train)
    pred = model.predict(X_test_s)

    mae = mean_absolute_error(y_test, pred)
    mse = mean_squared_error(y_test, pred)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_test, pred)

    results.append([name, mae, mse, rmse, r2])

df_results = pd.DataFrame(
    results,
    columns=["Model", "MAE", "MSE", "RMSE", "R2"]
)

print("REGRESSION MODEL PERFORMANCE:\n")
print(df_results.to_string(index=False))


# ---------------- Part B: Gradient Descent ----------------
class GradientDescentLR:
    def __init__(self, lr=0.01, iters=1500):
        self.lr = lr
        self.iters = iters

    def fit(self, X, y):
        n, m = X.shape
        self.w = np.zeros(m)
        self.b = 0.0
        self.loss = []

        for _ in range(self.iters):
            y_pred = X @ self.w + self.b
            error = y_pred - y

            self.w -= self.lr * (X.T @ error / n)
            self.b -= self.lr * error.mean()

            self.loss.append(np.mean(error ** 2))

        return self

    def predict(self, X):
        return X @ self.w + self.b


gd = GradientDescentLR(lr=0.01, iters=1500)
gd.fit(X_train_s, y_train)

pred_gd = gd.predict(X_test_s)

gd_mae = mean_absolute_error(y_test, pred_gd)
gd_mse = mean_squared_error(y_test, pred_gd)
gd_rmse = np.sqrt(gd_mse)
gd_r2 = r2_score(y_test, pred_gd)

print("\nGRADIENT DESCENT PERFORMANCE:")
print("MAE :", gd_mae)
print("MSE :", gd_mse)
print("RMSE:", gd_rmse)
print("R2  :", gd_r2)

plt.plot(gd.loss)
plt.title("Gradient Descent Loss Curve")
plt.xlabel("Iterations")
plt.ylabel("Mean Squared Error Loss")
plt.grid(True, alpha=0.3)
plt.show()
