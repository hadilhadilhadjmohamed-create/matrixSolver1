import numpy as np

class AdvancedAnalyzer:
    """Fournit une analyse complète des matrices."""

    def analyze(self, matrix):
        if not matrix:
            print("⚠️ Matrice vide.")
            return

        try:
            A = np.array(matrix, dtype=float)
        except Exception as e:
            print(f"Erreur: {e}")
            return

        n_rows, n_cols = A.shape
        total = np.sum(A)
        moyenne = np.mean(A)
        min_val = np.min(A)
        max_val = np.max(A)
        rank = np.linalg.matrix_rank(A)

        print("\n=== ANALYSE DE LA MATRICE ===")
        print(f"Dimensions : {n_rows} x {n_cols}")
        print(f"Rang (rank) : {rank}")
        print(f"Somme totale : {total:.3f}")
        print(f"Moyenne : {moyenne:.3f}")
        print(f"Valeur minimale : {min_val:.3f}")
        print(f"Valeur maximale : {max_val:.3f}")

        if n_rows == n_cols:
            det = np.linalg.det(A)
            print(f"Déterminant : {det:.3f}")
            if det != 0:
                print("Matrice inversible ✔️")
            else:
                print("Matrice singulière ❌")
        else:
            print("Matrice non carrée, déterminant non calculable.")
        print("="*40)
