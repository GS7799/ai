#set B )

import numpy as np

x = np.array([[0,0], [0,1], [1,0], [1,1]])
t = np.array([[0], [1], [1], [0]])

w1 = np.random.rand(2, 2)
w2 = np.random.rand(2, 1)

lr = 0.5

def sigmoid(x):
    return 1 / (1 + np.exp(-x))

for epoch in range(10000):

    h = sigmoid(np.dot(x, w1))
    y = sigmoid(np.dot(h, w2))

    error = t - y

    d2 = error * y * (1-y)
    d1 = np.dot(d2, w2.T) * h * (1-h)

    w2 += lr * np.dot(h.T, d2)
    w1 += lr * np.dot(x.T, d1)

print("XOR Output:")
print(np.round(y))
