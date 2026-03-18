import numpy as np

def solve_linear_system(A: np.ndarray, b: np.ndarray):
    
    print("--- Solving the System ---")
    print("Coefficient Matrix (A):\n", A)
    print("\nConstant Vector (b):\n", b)

    try:
        # Solve for x
        solution = np.linalg.solve(A, b)
        print("\nSolution (Vector x):\n", solution)
        
        verification = A @ solution
        print("\nVerification (A @ x):\n", verification)
        
        # Check if the verification is close to the original b vector
        if np.allclose(verification, b):
            print("\n✅ Verification successful! The solution is correct.")
        else:
            print("\n❌ Verification failed. Something went wrong.")

    except np.linalg.LinAlgError:
        print("\n❌ Error: The coefficient matrix A is singular.")
        print("This means the system has either no solution or infinitely many solutions.")
    except ValueError as e:
        print(f"\n❌ Error: {e}")


if __name__ == "__main__":
    
    # --- Example 1: A 2x2 System ---
    # Consider the system of equations:
    #  2x + 3y = 6
    #  4x + 1y = 4
    
    # Define the coefficient matrix A
    A1 = np.array([[2, 3],
                   [4, 1]])
    
    # Define the constant vector b
    b1 = np.array([6, 4])

    print("### Example 1: 2x2 System ###")
    solve_linear_system(A1, b1)
    
    print("\n" + "="*50 + "\n")

    # --- Example 2: A 3x3 System ---
    # Consider the system:
    #  1x + 1y + 1z = 6
    #  2x + 1y + 3z = 13
    #  1x + 3y + 2z = 13
    
    # Define the 3x3 coefficient matrix A
    A2 = np.array([[1, 1, 1],
                   [2, 1, 3],
                   [1, 3, 2]])
    
    # Define the constant vector b
    b2 = np.array([6, 13, 13])

    print("### Example 2: 3x3 System ###")
    solve_linear_system(A2, b2)

    print("\n" + "="*50 + "\n")

    # --- Example 3: A System with No Solution ---
    # Consider the system of parallel lines:
    #  1x + 1y = 5
    #  1x + 1y = 10
    # This system is impossible to solve.

    A3 = np.array([[1, 1],
                   [1, 1]]) 
    
    b3 = np.array([5, 10])

    print("### Example 3: System with No Solution ###")
    solve_linear_system(A3, b3)
