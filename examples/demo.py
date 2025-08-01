from neurocraft.core.simulator import AgentSimulator
from neurocraft.utils.visuals import plot_memory
import numpy as np

agent = AgentSimulator()
memory_log = []

for i in range(50):
    stimulus = np.sin(i / 5.0) * np.ones(32)
    response = agent.perceive(stimulus)
    memory_log = agent.recall()

plot_memory(memory_log)