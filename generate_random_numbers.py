# random_stats.py

import numpy as np
import matplotlib.pyplot as plt

def generate_and_analyze_random_data():

    np.random.seed(42)
    mean_of_distribution = 100
    std_dev_of_distribution = 15
    num_samples = 1000

    # Generate the random data
    data = np.random.normal(loc=mean_of_distribution, 
                            scale=std_dev_of_distribution, 
                            size=num_samples)

    print("--- Generated Data & Basic Statistics ---")
    print(f"Generated {num_samples} random numbers.")
    print(f"Data was drawn from a Normal Distribution with mean={mean_of_distribution} and std={std_dev_of_distribution}.\n")
    
    # --- 2. Compute Basic Statistics ---
    calculated_mean = np.mean(data)
    calculated_median = np.median(data)
    calculated_std = np.std(data) 
    calculated_var = np.var(data) 
    min_val = np.min(data)
    max_val = np.max(data)
    
    # --- 3. Display the Results ---
    print("Calculated Statistics:")
    print(f"  Mean (Average):          {calculated_mean:.2f}")
    print(f"  Median (Middle Value):   {calculated_median:.2f}")
    print(f"  Standard Deviation:      {calculated_std:.2f}")
    print(f"  Variance:                {calculated_var:.2f}")
    print(f"  Minimum Value:           {min_val:.2f}")
    print(f"  Maximum Value:           {max_val:.2f}")
    print(f"  Range (Max - Min):       {max_val - min_val:.2f}")

    # --- 4. Visualize the Data ---
    plt.figure(figsize=(10, 6))
    plt.hist(data, bins=30, color='skyblue', edgecolor='black', alpha=0.7, label='Data Distribution')
    plt.axvline(calculated_mean, color='red', linestyle='dashed', linewidth=2, label=f'Mean: {calculated_mean:.2f}')
    plt.axvline(calculated_median, color='green', linestyle='dashed', linewidth=2, label=f'Median: {calculated_median:.2f}')

    plt.title('Histogram of Randomly Generated Data')
    plt.xlabel('Value')
    plt.ylabel('Frequency')
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.show()

if __name__ == "__main__":
    generate_and_analyze_random_data()