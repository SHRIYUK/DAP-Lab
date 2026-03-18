import numpy as np

def compute_dot_product(vec1: np.ndarray, vec2: np.ndarray) -> float:
    return vec1 @ vec2

def compute_cross_product(vec1: np.ndarray, vec2: np.ndarray) -> np.ndarray:
    
    if vec1.shape[0] != 3 or vec2.shape[0] != 3:
        raise ValueError("Cross product is only defined for 3D vectors.")
        
    return np.cross(vec1, vec2)

if __name__ == "__main__":
    
    # --- Define Sample Vectors ---
    vector_a = np.array([2, 3, 4])
    vector_b = np.array([5, 6, 7])

    print("--- Vector Operations ---")
    print(f"Vector A: {vector_a}")
    print(f"Vector B: {vector_b}")

    # --- 1. Compute Dot Product ---
    print("\n--- Dot Product (A · B) ---")
    dot_result = compute_dot_product(vector_a, vector_b)
    print(f"Dot Product Result (Scalar): {dot_result}")

    print("\n" + "="*40 + "\n")
    
    # --- 2. Compute Cross Product ---
    print("--- Cross Product (A x B) ---")
    try:
        cross_result = compute_cross_product(vector_a, vector_b)
        print(f"Cross Product Result (Vector): {cross_result}")

        is_perpendicular_to_a = np.isclose(compute_dot_product(cross_result, vector_a), 0)
        is_perpendicular_to_b = np.isclose(compute_dot_product(cross_result, vector_b), 0)

        print("\n--- Verification ---")
        print(f"Is the result perpendicular to Vector A? {is_perpendicular_to_a}")
        print(f"Is the result perpendicular to Vector B? {is_perpendicular_to_b}")
        if is_perpendicular_to_a and is_perpendicular_to_b:
            print("✅ Verification successful: The cross product is orthogonal to both vectors.")

    except ValueError as e:
        print(f"Error: {e}")

    print("\n" + "="*40 + "\n")
    
    # --- Example with 2D Vectors ---
    vec_2d_a = np.array([1, 2])
    vec_2d_b = np.array([3, 4])
    
    print("--- Cross Product with 2D Vectors ---")
    print(f"2D Vector A: {vec_2d_a}")
    print(f"2D Vector B: {vec_2d_b}")
    print("NumPy treats them as [1, 2, 0] and [3, 4, 0]")
    cross_2d_result = np.cross(vec_2d_a, vec_2d_b)
    print(f"Cross Product Result: {cross_2d_result}")
    print("The resulting vector is along the z-axis, as expected.")
