import numpy as np

def main():
    
    data = np.array([15, 20, 22, 25, 30, 35, 40, 40, 45])
    
    print("--- 1D Dataset Statistics ---")
    print(f"Dataset: {data}\n")

    mean_val = np.mean(data)
    print(f"Mean (Average): {mean_val:.2f}")

    median_val = np.median(data)
    print(f"Median (Middle Value): {median_val:.2f}")

    variance_val = np.var(data)
    print(f"Variance (Population): {variance_val:.2f}")

    std_dev_val = np.std(data)
    print(f"Standard Deviation (Population): {std_dev_val:.2f}")
    
    
    print("\n" + "="*40 + "\n")
    
    sample_variance = np.var(data, ddof=1)
    sample_std_dev = np.std(data, ddof=1)
    print("--- Population vs. Sample ---")
    print(f"Sample Variance (ddof=1): {sample_variance:.2f}")
    print(f"Sample Standard Deviation (ddof=1): {sample_std_dev:.2f}")

    print("\n" + "="*40 + "\n")

    matrix_data = np.array([
        [10, 20, 30],
        [40, 50, 60],
        [70, 80, 90]
    ])

    print("--- 2D Matrix Statistics ---")
    print("Matrix Data:\n", matrix_data, "\n")

    # Calculate the mean for each column
    column_mean = np.mean(matrix_data, axis=0)
    print(f"Mean of each column (axis=0): {column_mean}")

    # Calculate the mean for each row
    row_mean = np.mean(matrix_data, axis=1)
    print(f"Mean of each row (axis=1): {row_mean}")
    
    # The same `axis` logic applies to np.median(), np.var(), and np.std().


if __name__ == "__main__":
    main()