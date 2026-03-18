# performance_comparison.py

import numpy as np
import time

def compare_sum_performance():
    SIZE = 10_000_000  # 10 million elements

    print(f"Creating a dataset with {SIZE:,} elements...")
    
    python_list = list(range(SIZE))
    numpy_array = np.arange(SIZE)

    print("Setup complete.\n")

    print("--- Timing Python List Sum ---")
    start_time = time.perf_counter()
    list_sum = sum(python_list)
    end_time = time.perf_counter()
    list_duration = end_time - start_time
    
    print(f"Result: {list_sum}")
    print(f"Time taken: {list_duration:.6f} seconds")

    print("\n" + "="*40 + "\n")

    print("--- Timing NumPy Array Sum ---")
    start_time = time.perf_counter()
    numpy_sum = numpy_array.sum()  
    end_time = time.perf_counter()
    numpy_duration = end_time - start_time
    
    print(f"Result: {numpy_sum}")
    print(f"Time taken: {numpy_duration:.6f} seconds")

    print("\n" + "="*40 + "\n")
    
    print("--- Performance Comparison ---")
    if list_duration > 0:
        speedup = list_duration / numpy_duration
        print(f"NumPy was approximately {speedup:.2f} times FASTER than the Python list.")
    else:
        print("Python list execution time was too small to measure accurately.")

    assert list_sum == numpy_sum, "The sums are not equal! Something is wrong."


if __name__ == "__main__":
    compare_sum_performance()
    
    print("\n" + "="*40 + "\n")
    
    print("--- Why is NumPy so much faster? ---")
    print("""
    1. Vectorization: NumPy operations are implemented in pre-compiled C/Fortran.
       When you call numpy_array.sum(), you are executing a highly optimized,
       low-level function, not a slow Python loop.

    2. Contiguous Memory: NumPy arrays store data in a single, continuous block
       of memory. This allows the CPU to access it very efficiently (good cache
       locality). Python lists are arrays of pointers to objects, which are
       scattered all over in memory, leading to slower access.

    3. Homogeneous Data Types: NumPy arrays have a fixed, single data type
       (e.g., int64). This removes the overhead of type-checking that Python
       has to do for every element in a list (which can hold mixed types).
    """)
