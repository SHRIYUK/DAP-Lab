import numpy as np

def get_matrix_from_user(matrix_name: str) -> np.ndarray:
    while True:
        try:
            rows = int(input(f"Enter the number of rows for Matrix {matrix_name}: "))
            cols = int(input(f"Enter the number of columns for Matrix {matrix_name}: "))
            if rows <= 0 or cols <= 0:
                print("Error: Dimensions must be positive integers. Please try again.")
                continue

            matrix_data = []
            print(f"Enter the values for Matrix {matrix_name} row by row, separated by spaces.")
            
            for i in range(rows):
                while True:
                    row_input = input(f"Row {i + 1}: ")
                    row_elements = row_input.strip().split()
                    
                    if len(row_elements) != cols:
                        print(f"Error: Expected {cols} elements, but got {len(row_elements)}. Please re-enter the row.")
                        continue
                    
                    try:
                        row = [float(num) for num in row_elements]
                        matrix_data.append(row)
                        break
                    except ValueError:
                        print("Error: Invalid input. Please enter only numbers separated by spaces.")
                
            return np.array(matrix_data)

        except ValueError:
            print("Error: Invalid input for dimensions. Please enter whole numbers.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            return None 

def add_matrices(mat1: np.ndarray, mat2: np.ndarray) -> np.ndarray:
    """Adds two matrices element-wise."""
    if mat1.shape != mat2.shape:
        raise ValueError(f"Matrices must have the same shape for addition. "
                         f"Got shapes {mat1.shape} and {mat2.shape}.")
    return mat1 + mat2

def multiply_matrices(mat1: np.ndarray, mat2: np.ndarray) -> np.ndarray:
    """Performs matrix multiplication (dot product) on two matrices."""
    if mat1.shape[1] != mat2.shape[0]:
        raise ValueError(f"Number of columns in the first matrix ({mat1.shape[1]}) "
                         f"must equal the number of rows in the second matrix ({mat2.shape[0]}).")
    return mat1 @ mat2

if __name__ == "__main__":
    
    print("--- Matrix Operations: User-Defined Matrices ---")
    
   
    matrix_a = get_matrix_from_user("A")
    if matrix_a is None: exit() 

    print("\n" + "-"*40 + "\n")

    matrix_b = get_matrix_from_user("B")
    if matrix_b is None: exit() 

    print("\n" + "="*40 + "\n")

    print("--- Your Matrices ---")
    print("Matrix A:\n", matrix_a)
    print("\nMatrix B:\n", matrix_b)

    # --- Perform Addition ---
    print("\n--- Matrix Addition (A + B) ---")
    try:
        sum_result = add_matrices(matrix_a, matrix_b)
        print("Result:\n", sum_result)
    except ValueError as e:
        print(f"Could not perform addition: {e}")

    print("\n" + "="*40 + "\n")
    
    # --- Perform Multiplication ---
    print("--- Matrix Multiplication (A @ B) ---")
    try:
        product_result = multiply_matrices(matrix_a, matrix_b)
        print("Result:\n", product_result)
    except ValueError as e:
        print(f"Could not perform multiplication: {e}")
