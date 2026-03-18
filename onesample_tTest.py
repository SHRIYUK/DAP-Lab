import numpy as np
from scipy import stats

np.random.seed(0)
sample_data = np.random.normal(loc=100, scale=15, size=50)
population_mean_hypothesized = 105

t_statistic, p_value = stats.ttest_1samp(sample_data, popmean=population_mean_hypothesized)

sample_mean = np.mean(sample_data)

print(f"Hypothesized Population Mean (μ): {population_mean_hypothesized}")
print(f"Sample Mean (x̄): {sample_mean:.4f}")
print(f"T-statistic: {t_statistic:.4f}")
print(f"P-value: {p_value:.4f}")

alpha = 0.05
print(f"\nSignificance level (α): {alpha}")

if p_value < alpha:
    print("Result: The p-value is less than α.")
    print("Interpretation: We reject the null hypothesis.")
    print(f"There is sufficient evidence to conclude that the true population mean is significantly different from {population_mean_hypothesized}.")
else:
    print("Result: The p-value is greater than or equal to α.")
    print("Interpretation: We fail to reject the null hypothesis.")
    print(f"There is not enough evidence to conclude that the true population mean is different from {population_mean_hypothesized}.")