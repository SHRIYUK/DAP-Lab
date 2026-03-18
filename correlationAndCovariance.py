import numpy as np

x = np.random.rand(100) * 20
y = 3 * x - 5 + np.random.randn(100) * 5

cov_matrix = np.cov(x, y)
covariance_xy = cov_matrix[0, 1]

corr_matrix = np.corrcoef(x, y)
correlation_xy = corr_matrix[0, 1]

print("--- NumPy Calculation ---")
print(f"Covariance Matrix:\n{cov_matrix}")
print(f"\nCovariance between X and Y: {covariance_xy:.4f}")
print(f"\nCorrelation Matrix:\n{corr_matrix}")
print(f"\nCorrelation Coefficient between X and Y: {correlation_xy:.4f}")

print("\n" + "="*40 + "\n")

import pandas as pd

df = pd.DataFrame({'Variable_X': x, 'Variable_Y': y})

cov_matrix_pandas = df.cov()
covariance_xy_pandas = cov_matrix_pandas.loc['Variable_X', 'Variable_Y']

corr_matrix_pandas = df.corr()
correlation_xy_pandas = corr_matrix_pandas.loc['Variable_X', 'Variable_Y']

print("--- Pandas Calculation ---")
print("DataFrame Head:")
print(df.head())
print(f"\nCovariance Matrix:\n{cov_matrix_pandas}")
print(f"\nCovariance between X and Y: {covariance_xy_pandas:.4f}")
print(f"\nCorrelation Matrix:\n{corr_matrix_pandas}")
print(f"\nCorrelation Coefficient between X and Y: {correlation_xy_pandas:.4f}")