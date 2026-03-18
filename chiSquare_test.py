import numpy as np
from scipy.stats import chi2

observed_data = np.array([[10, 20, 30],
                          [15, 25, 5]])

row_sums = observed_data.sum(axis=1).reshape(-1, 1)
col_sums = observed_data.sum(axis=0).reshape(1, -1)
grand_total = observed_data.sum()

expected_freq = (row_sums * col_sums) / grand_total

chi2_stat = ((observed_data - expected_freq)**2 / expected_freq).sum()

dof = (observed_data.shape[0] - 1) * (observed_data.shape[1] - 1)

p_value = chi2.sf(chi2_stat, dof)

print("--- Chi-Square Test for Independence ---")
print("Observed Data:")
print(observed_data)

print("\nExpected Frequencies:")
print(np.round(expected_freq, 2))

print(f"\nChi-Square Statistic: {chi2_stat:.4f}")
print(f"Degrees of Freedom: {dof}")
print(f"P-value: {p_value:.4f}")

alpha = 0.05
print(f"\nSignificance level (α): {alpha}")

if p_value < alpha:
    print("\nInterpretation: The p-value is less than α.")
    print("We reject the null hypothesis of independence.")
    print("There is a statistically significant association between the variables.")
else:
    print("\nInterpretation: The p-value is greater than or equal to α.")
    print("We fail to reject the null hypothesis of independence.")
    print("There is no statistically significant association between the variables.")