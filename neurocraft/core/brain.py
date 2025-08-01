import numpy as np

class VirtualBrain:
    def __init__(self, layers=[32, 64, 32], activation=np.tanh):
        self.activation = activation
        self.weights = [np.random.randn(i, j) * 0.1 for i, j in zip(layers[:-1], layers[1:])]
        self.biases = [np.zeros((1, j)) for j in layers[1:]]

    def forward(self, x):
        for w, b in zip(self.weights, self.biases):
            x = self.activation(np.dot(x, w) + b)
        return x