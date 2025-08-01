import matplotlib.pyplot as plt
import numpy as np

def plot_memory(memory):
    stimuli = np.array([m[0] for m in memory])
    responses = np.array([m[1][0] for m in memory])
    plt.plot(stimuli, label='Stimuli')
    plt.plot(responses, label='Responses')
    plt.legend()
    plt.title('Stimuli vs Responses')
    plt.show()