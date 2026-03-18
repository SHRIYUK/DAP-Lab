import pandas as pd
import numpy as np

def create_frequency_distribution(data, bins=10):
    if isinstance(data, (list, np.ndarray)):
        series = pd.Series(data)
    else:
        series = data
    
    counts, bin_edges = np.histogram(series.dropna(), bins=bins)
    
    freq_table = pd.DataFrame({
        'Bin Range': [f'{bin_edges[i]:.2f}-{bin_edges[i+1]:.2f}' for i in range(len(bin_edges)-1)],
        'Frequency': counts,
        'Percentage': (counts / len(series.dropna())) * 100
    })
    
    return freq_table

sample_data = np.random.normal(50, 15, 100)
result = create_frequency_distribution(sample_data, bins=8)
print(result)

