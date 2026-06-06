import numpy as np

def input_matrix(name):
    print(f"\nEnter {name} row by row (space separated):")
    while True:
        try:
            n = int(input("Enter size of matrix (2, 3 or 4): "))
            break
        except ValueError:
            print("Please enter only a number like 2, 3 or 4")
    matrix = []
    for i in range(n):
        while True:
            try:
                row = list(map(int, input(f"Row {i+1}: ").split()))
                if len(row) != n:
                    print(f"Enter exactly {n} numbers")
                    continue
                matrix.append(row)
                break
            except ValueError:
                print("Enter numbers only")
    return np.array(matrix), n

def display_matrix(matrix, label):
    print(f"\n{label}:")
    for row in matrix:
        print(row)

def add_matrices(A, B):
    result = A + B
    display_matrix(result, "Addition Result (A + B)")

def subtract_matrices(A, B):
    result = A - B
    display_matrix(result, "Subtraction Result (A - B)")

def multiply_matrices(A, B):
    result = np.dot(A, B)
    display_matrix(result, "Multiplication Result (A x B)")

def transpose_matrix(A):
    result = A.T
    display_matrix(result, "Transpose of A")

def determinant(A):
    det = np.linalg.det(A)
    print(f"\nDeterminant of A = {round(det, 2)}")

print("=== Matrix Operations Tool ===")

A, n = input_matrix("Matrix A")
B, _ = input_matrix("Matrix B")

display_matrix(A, "Matrix A")
display_matrix(B, "Matrix B")

while True:
    print("\nChoose an operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Transpose")
    print("5. Determinant")
    print("6. Exit")

    choice = input("\nEnter choice (1-6): ")

    if choice == '1':
        add_matrices(A, B)
    elif choice == '2':
        subtract_matrices(A, B)
    elif choice == '3':
        multiply_matrices(A, B)
    elif choice == '4':
        transpose_matrix(A)
    elif choice == '5':
        determinant(A)
    elif choice == '6':
        print("Exiting...")
        break
    else:
        print("Invalid choice. Try again.")