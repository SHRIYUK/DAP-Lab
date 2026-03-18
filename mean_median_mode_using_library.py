import numpy as np
from scipy import stats
from collections import Counter

def calculate_mean_manual(data):
    if not data:
        return 0
    return sum(data) / len(data)

def calculate_median_manual(data):
    if not data:
        return 0
    sorted_data = sorted(data)
    n = len(sorted_data)
    mid_index = n // 2
    
    if n % 2 == 1:
        return sorted_data[mid_index]
    else:
        return (sorted_data[mid_index - 1] + sorted_data[mid_index]) / 2

def calculate_mode_manual(data):
    if not data:
        return []
    
    counts = Counter(data)
    max_count = max(counts.values())
    
    modes = [key for key, value in counts.items() if value == max_count]
    return modes

def calculate_mean_library(data):
    return np.mean(data)

def calculate_median_library(data):
    return np.median(data)

def calculate_mode_library(data):
    mode_result = stats.mode(data, keepdims=False)
    return mode_result.mode

if __name__ == "__main__":
    
    sample_data = [1, 2, 2, 3, 4, 5, 5, 5, 6, 7, 8, 9, 9]
    
    print(f"--- Analyzing Dataset: {sample_data} ---")
    print(f"Dataset Size: {len(sample_data)} elements\n")

    print("--- Mean (Average) ---")
    manual_mean = calculate_mean_manual(sample_data)
    library_mean = calculate_mean_library(sample_data)
    print(f"Manual Calculation:   {manual_mean:.2f}")
    print(f"Library (NumPy):      {library_mean:.2f}")

    print("\n" + "="*40 + "\n")

    print("--- Median (Middle Value) ---")
    manual_median = calculate_median_manual(sample_data)
    library_median = calculate_median_library(sample_data)
    print(f"Manual Calculation:   {manual_median}")
    print(f"Library (NumPy):      {library_median}")

    print("\n" + "="*40 + "\n")

    print("--- Mode (Most Frequent Value) ---")
    manual_mode = calculate_mode_manual(sample_data)
    library_mode = calculate_mode_library(sample_data)
    print(f"Manual Calculation:   {manual_mode}")
    print(f"Library (SciPy):      {library_mode}")
    print("\nNote: Our manual function finds ALL modes. SciPy returns only the smallest mode.")

    print("\n" + "="*50 + "\n")

    even_data = [10, 20, 30, 40, 50, 60]
    print(f"--- Analyzing Even-Sized Dataset: {even_data} ---")
    print("--- Median (Middle Value) ---")
    manual_median_even = calculate_median_manual(even_data)
    library_median_even = calculate_median_library(even_data)
    print(f"Manual Calculation:   {manual_median_even}")
    print(f"Library (NumPy):      {library_median_even}")
    
    print("\n" + "="*50 + "\n")
    