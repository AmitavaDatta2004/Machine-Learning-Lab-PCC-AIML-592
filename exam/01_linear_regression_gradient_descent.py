import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_diabetes

# Load Diabetes dataset
# X -> input feature (BMI)
# y -> target (disease progression)
data = load_diabetes()
X = data.data[:, 2]     # BMI feature
y = data.target

# Initialize parameters
# m -> slope
# c -> intercept
m = 0
c = 0

# Learning rate (step size)
lr = 0.01

# Number of iterations
epochs = 1000

# Number of data points
n = len(X)

# Gradient Descent Algorithm
for i in range(epochs):

    # Linear Regression equation:
    # y_pred = m*x + c
    y_pred = m * X + c

    # Mean Squared Error (Loss Function):
    # MSE = (1/n) * Σ(y - y_pred)^2

    # Partial derivative of loss w.r.t m:
    # dm = (-2/n) * Σ x * (y - y_pred)
    dm = (-2/n) * sum(X * (y - y_pred))

    # Partial derivative of loss w.r.t c:
    # dc = (-2/n) * Σ (y - y_pred)
    dc = (-2/n) * sum(y - y_pred)

    # Update parameters using Gradient Descent
    # m = m - lr * dm
    # c = c - lr * dc
    m = m - lr * dm
    c = c - lr * dc

# Print final parameters
print("Slope (m):", m)
print("Intercept (c):", c)

# Plot the data points and fitted regression line
plt.scatter(X, y)
plt.plot(X, m * X + c)
plt.xlabel("BMI")
plt.ylabel("Disease Progression")
plt.title("Linear Regression using Gradient Descent")
plt.show()
