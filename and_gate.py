import numpy as np

# AND gate inputs
X = np.array([
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 1]
])

# Expected outputs
y = np.array([0, 0, 0, 1])

# Initialize weights and bias
weights = np.zeros(2)
bias = 0
learning_rate = 0.1

# Train perceptron
for epoch in range(10):
    for i in range(len(X)):
        prediction = 1 if np.dot(X[i], weights) + bias >= 0 else 0
        error = y[i] - prediction

        weights += learning_rate * error * X[i]
        bias += learning_rate * error

print("Weights:", weights)
print("Bias:", bias)

print("\nPredictions:")
for x in X:
    output = 1 if np.dot(x, weights) + bias >= 0 else 0
    print(f"{x} -> {output}")
