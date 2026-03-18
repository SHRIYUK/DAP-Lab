import numpy as np

def main():
    original_array = np.arange(12)
    
    print("--- Original 1D Array ---")
    print(f"Array: {original_array}")
    print(f"Shape: {original_array.shape}") 
    print(f"Dimensions: {original_array.ndim}")
    print("\n" + "="*40 + "\n")

    reshaped_2d = original_array.reshape(3, 4)
    print("--- Reshaped to 2D (3x4 Matrix) ---")
    print(reshaped_2d)
    print(f"Shape: {reshaped_2d.shape}")

    reshaped_3d = original_array.reshape(2, 3, 2)
    print("\n--- Reshaped to 3D (2x3x2 Tensor) ---")
    print(reshaped_3d)
    print(f"Shape: {reshaped_3d.shape}")

    reshaped_auto = original_array.reshape(4, -1) 
    print("\n--- Reshaped with Automatic Dimension (4, -1) ---")
    print(reshaped_auto)
    print(f"Shape: {reshaped_auto.shape}")

    print("\n" + "="*40 + "\n")
    
    print("--- Flattening the 3D Array ---")
    print("Original 3D Array:\n", reshaped_3d)

    flattened_view = np.ravel(reshaped_3d)
    print("\nFlattened with np.ravel():")
    print(flattened_view)

    flattened_copy = reshaped_3d.flatten()
    print("\nFlattened with .flatten():")
    print(flattened_copy)
    
    flattened_reshape = reshaped_3d.reshape(-1)
    print("\nFlattened with .reshape(-1):")
    print(flattened_reshape)

    print("\n" + "="*40 + "\n")
    
    print("--- Demonstrating View vs. Copy ---")
    print("Original 3D array (first element):", reshaped_3d[0, 0, 0])

    flattened_view[0] = 999
    print("\nAfter modifying flattened_view[0] to 999...")
    print("Original 3D array (first element) CHANGED:", reshaped_3d[0, 0, 0])

    flattened_copy[1] = 888
    print("\nAfter modifying flattened_copy[1] to 888...")
    print("Original 3D array (second element) DID NOT CHANGE:", reshaped_3d[0, 0, 1])

if __name__ == "__main__":
    main()