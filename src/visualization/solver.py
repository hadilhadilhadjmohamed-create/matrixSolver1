import numpy as np

class Solver:
    """Résout le système Ax = b par plusieurs méthodes."""

    def solve_numpy(self, matrix, vector):
        """Méthode directe avec NumPy"""
        try:
            A = np.array(matrix, dtype=float)
            b = np.array(vector, dtype=float)
            x = np.linalg.solve(A, b)
            return x.tolist()
        except np.linalg.LinAlgError as e:
            print(f"⚠️ Impossible de résoudre : {e}")
            return None

    def solve_gauss(self, matrix, vector):
        """Élimination de Gauss (directe)"""
        A = [row[:] for row in matrix]  # copie profonde
        b = vector[:]
        n = len(A)

        # Forward elimination
        for i in range(n):
            # Pivot
            max_row = max(range(i, n), key=lambda r: abs(A[r][i]))
            A[i], A[max_row] = A[max_row], A[i]
            b[i], b[max_row] = b[max_row], b[i]

            if abs(A[i][i]) < 1e-12:
                print("⚠️ Matrice singulière")
                return None

            for j in range(i+1, n):
                factor = A[j][i]/A[i][i]
                for k in range(i, n):
                    A[j][k] -= factor*A[i][k]
                b[j] -= factor*b[i]

        # Back substitution
        x = [0]*n
        for i in reversed(range(n)):
            x[i] = (b[i] - sum(A[i][j]*x[j] for j in range(i+1, n))) / A[i][i]
        return x

    def solve_jacobi(self, matrix, vector, tol=1e-6, max_iter=1000):
        """Méthode itérative de Jacobi"""
        A = np.array(matrix, dtype=float)
        b = np.array(vector, dtype=float)
        n = len(A)
        x = np.zeros(n)
        x_new = np.zeros(n)

        for iteration in range(max_iter):
            for i in range(n):
                s = sum(A[i][j]*x[j] for j in range(n) if j != i)
                if abs(A[i][i]) < 1e-12:
                    print("⚠️ Pivot nul dans Jacobi")
                    return None
                x_new[i] = (b[i] - s)/A[i][i]
            if np.linalg.norm(x_new - x, np.inf) < tol:
                return x_new.tolist()
            x[:] = x_new[:]
        print("⚠️ Jacobi n'a pas convergé après max_iter")
        return x.tolist()
