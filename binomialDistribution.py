import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import binom

n = 20
p = 0.6
num_simulations = 10000

k_values = np.arange(0, n + 1)
pmf_values = binom.pmf(k_values, n, p)

simulated_data = np.random.binomial(n, p, size=num_simulations)

plt.figure(figsize=(10, 6))
plt.bar(k_values, pmf_values, alpha=0.7, label='Theoretical PMF', color='blue', edgecolor='black')
plt.hist(simulated_data, bins=np.arange(n+2)-0.5, density=True, alpha=0.5, label='Simulation Results', color='orange')
plt.title(f'Binomial Distribution PMF and Simulation (n={n}, p={p})')
plt.xlabel('Number of Successes (k)')
plt.ylabel('Probability')
plt.xticks(k_values)
plt.legend()
plt.grid(axis='y', alpha=0.3)
plt.show()