import numpy as np

def find_transpose(matrix: np.ndarray) -> np.ndarray:
    return matrix.T

def find_inverse(matrix: np.ndarray) -> np.ndarray:

    if matrix.shape[0] != matrix.shape[1]:
        raise ValueError("Inverse is only defined for square matrices.")

    try:
        return np.linalg.inv(matrix)
    except np.linalg.LinAlgError:
        raise ValueError("Matrix is singular and cannot be inverted.")


if __name__ == "__main__":
    
   
    print("--- Matrix Transpose ---")
    matrix_a = np.array([[1, 2, 3],
                         [4, 5, 6]])

    print("Original Matrix A (2x3):\n", matrix_a)
    
    transpose_a = find_transpose(matrix_a)
    print("\nTranspose of A (3x2):\n", transpose_a)

    print("\n" + "="*40 + "\n")

    print("--- Matrix Inverse (Valid Case) ---")
    matrix_b = np.array([[4, 7],
                         [2, 6]])

    print("Original Matrix B:\n", matrix_b)
    
    try:
        inverse_b = find_inverse(matrix_b)
        print("\nInverse of B:\n", inverse_b)
        
        identity_check = np.round(matrix_b @ inverse_b, decimals=5) 
        print("\nVerification (B @ B_inv):\n", identity_check)

    except ValueError as e:
        print(f"\nError: {e}")

    print("\n" + "="*40 + "\n")

    print("--- Matrix Inverse (Singular Matrix Case) ---")
    singular_matrix = np.array([[1, 2],
                                [2, 4]])

    print("Original Singular Matrix:\n", singular_matrix)

    try:
        find_inverse(singular_matrix)
    except ValueError as e:
        print(f"\nExpected Error: {e}")

    print("\n" + "="*40 + "\n")

    print("--- Matrix Inverse (Non-Square Matrix Case) ---")
    non_square_matrix = np.array([[1, 2, 3],
                                  [4, 5, 6]])

    print("Original Non-Square Matrix:\n", non_square_matrix)
    
    try:
        find_inverse(non_square_matrix)
    except ValueError as e:
        print(f"\nExpected Error: {e}")
