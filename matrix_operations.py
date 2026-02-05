import numpy as np

def input_matrix(name):
    rows = int(input(f"Enter number of rows for Matrix {name}: "))
    cols = int(input(f"Enter number of columns for Matrix {name}: "))
    print(f"Enter elements row-wise for Matrix {name}:")

    matrix = []
    for i in range(rows):
        row = list(map(float, input(f"Row {i + 1}: ").split()))
        matrix.append(row)

    return np.array(matrix)


def display_matrix(title, matrix):
    print("\n" + title)
    print("-" * len(title))
    print(matrix)


def main():
    print("\n===== MATRIX OPERATIONS TOOL =====")

    while True:
        print("\nChoose an operation:")
        print("1. Matrix Addition")
        print("2. Matrix Subtraction")
        print("3. Matrix Multiplication")
        print("4. Matrix Transpose")
        print("5. Matrix Determinant")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            A = input_matrix("A")
            B = input_matrix("B")

            if A.shape == B.shape:
                result = A + B
                display_matrix("Addition Result", result)
            else:
                print("❌ Matrices must have the same dimensions")

        elif choice == "2":
            A = input_matrix("A")
            B = input_matrix("B")

            if A.shape == B.shape:
                result = A - B
                display_matrix("Subtraction Result", result)
            else:
                print("❌ Matrices must have the same dimensions")

        elif choice == "3":
            A = input_matrix("A")
            B = input_matrix("B")

            if A.shape[1] == B.shape[0]:
                result = np.dot(A, B)
                display_matrix("Multiplication Result", result)
            else:
                print("❌ Columns of Matrix A must equal rows of Matrix B")

        elif choice == "4":
            A = input_matrix("A")
            result = np.transpose(A)
            display_matrix("Transpose Result", result)

        elif choice == "5":
            A = input_matrix("A")

            if A.shape[0] == A.shape[1]:
                det = np.linalg.det(A)
                print("\nDeterminant Result")
                print("------------------")
                print(f"Determinant = {det:.2f}")
            else:
                print("❌ Determinant is defined only for square matrices")

        elif choice == "6":
            print("\nThank you for using Matrix Operations Tool 🚀")
            break

        else:
            print("❌ Invalid choice. Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()
