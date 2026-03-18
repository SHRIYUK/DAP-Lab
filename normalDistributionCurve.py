import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

x_axis = np.linspace(-15, 35, 500)

params = [
    (10, 1),
    (10, 2),
    (10, 3),
    (20, 1.5)
]

plt.figure(figsize=(12, 7))

for mean, std_dev in params:
    probability_density = norm.pdf(x_axis, loc=mean, scale=std_dev)
    plt.plot(x_axis, probability_density, label=f'μ={mean}, σ={std_dev}')

plt.title('Normal Distribution Curves with Different μ and σ')
plt.xlabel('Value')
plt.ylabel('Probability Density')
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()