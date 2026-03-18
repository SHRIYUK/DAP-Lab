import pandas as pd
import numpy as np

np.random.seed(42)
population_size = 1000
population_df = pd.DataFrame({
    'Age': np.random.randint(18, 70, size=population_size),
    'Income': np.random.normal(loc=55000, scale=12000, size=population_size).astype(int)
})
population_df['Income'] = population_df['Income'].clip(lower=25000)

sample_size = 100
sample_df = population_df.sample(n=sample_size, random_state=42)

population_summary = population_df.describe()
sample_summary = sample_df.describe()

comparison_summary = pd.concat([population_summary, sample_summary], axis=1, keys=['Population', 'Sample'])

print("--- Population vs. Sample Summary Statistics ---")
print(comparison_summary)