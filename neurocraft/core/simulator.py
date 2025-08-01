import numpy as np
from .brain import VirtualBrain

class AgentSimulator:
    def __init__(self, input_dim=32):
        self.brain = VirtualBrain([input_dim, 64, 64, 32])
        self.memory = []

    def perceive(self, stimulus):
        vector = np.array(stimulus).reshape(1, -1)
        response = self.brain.forward(vector)
        self.memory.append((stimulus, response.tolist()))
        return response.tolist()

    def recall(self):
        return self.memory