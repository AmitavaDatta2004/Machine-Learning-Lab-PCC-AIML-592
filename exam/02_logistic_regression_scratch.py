import numpy as np
from sklearn.datasets import load_breast_cancer

# Load Breast Cancer dataset
data = load_breast_cancer()
X = data.data          # features
y = data.target        # 0 = malignant, 1 = benign

# Normalize features (important for gradient descent)
X = (X - X.mean(axis=0)) / X.std(axis=0)

# Initialize parameters
m, n = X.shape
w = np.zeros(n)        # weights
b = 0                  # bias
lr = 0.01
epochs = 1000

# Sigmoid function
def sigmoid(z):
    return 1 / (1 + np.exp(-z))

# Gradient Descent
for i in range(epochs):

    # Linear combination
    z = np.dot(X, w) + b

    # Sigmoid activation
    y_pred = sigmoid(z)

    # Gradients (Binary Cross-Entropy loss)
    dw = (1/m) * np.dot(X.T, (y_pred - y))
    db = (1/m) * np.sum(y_pred - y)

    # Update parameters
    w = w - lr * dw
    b = b - lr * db

# Prediction (0 or 1)
y_hat = sigmoid(np.dot(X, w) + b)
y_hat = (y_hat >= 0.5).astype(int)

# Accuracy calculation
accuracy = np.mean(y_hat == y)
print("Training Accuracy:", accuracy)
