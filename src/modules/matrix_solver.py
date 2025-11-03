"""
Projet 1 - Solveur de systèmes linéaires et calcul matriciel avancé
Module principal pour la résolution de systèmes linéaires Ax = b
"""

import numpy as np
import time
import csv
import os
from typing import Tuple, List, Optional
import matplotlib.pyplot as plt


class MatrixSolver:
    """Classe principale pour résoudre des systèmes linéaires"""
    
    def __init__(self):
        self.matrix_A = None
        self.vector_b = None
        self.solution = None
        self.methods_results = {}
        
    def load_from_file(self, filepath: str) -> bool:
        """
        Charge un système linéaire depuis un fichier CSV ou TXT
        
        Format attendu:
        - Première ligne: dimensions (n, n+1) où n est la taille de la matrice
        - Lignes suivantes: coefficients de la matrice augmentée [A|b]
        """
        try:
            if filepath.endswith('.csv'):
                return self._load_csv(filepath)
            else:
                return self._load_txt(filepath)
        except Exception as e:
            print(f"Erreur lors du chargement du fichier: {e}")
            return False
    
    def _load_csv(self, filepath: str) -> bool:
        """Charge depuis un fichier CSV"""
        with open(filepath, 'r', newline='') as file:
            reader = csv.reader(file)
            rows = list(reader)
            
        if len(rows) < 2:
            return False
            
        # Première ligne: dimensions
        dimensions = [int(x) for x in rows[0]]
        n = dimensions[0]
        
        # Vérifier que nous avons assez de lignes
        if len(rows) < n + 1:
            return False
            
        # Charger la matrice augmentée
        augmented_matrix = np.array([[float(x) for x in row] for row in rows[1:n+1]])
        
        # Séparer A et b
        self.matrix_A = augmented_matrix[:, :-1]
        self.vector_b = augmented_matrix[:, -1]
        
        return True
    
    def _load_txt(self, filepath: str) -> bool:
        """Charge depuis un fichier TXT"""
        with open(filepath, 'r') as file:
            lines = file.readlines()
            
        if len(lines) < 2:
            return False
            
        # Première ligne: dimensions
        dimensions = [int(x) for x in lines[0].strip().split()]
        n = dimensions[0]
        
        # Vérifier que nous avons assez de lignes
        if len(lines) < n + 1:
            return False
            
        # Charger la matrice augmentée
        augmented_matrix = []
        for i in range(1, n + 1):
            row = [float(x) for x in lines[i].strip().split()]
            augmented_matrix.append(row)
            
        augmented_matrix = np.array(augmented_matrix)
        
        # Séparer A et b
        self.matrix_A = augmented_matrix[:, :-1]
        self.vector_b = augmented_matrix[:, -1]
        
        return True
    
    def gauss_elimination(self) -> Tuple[np.ndarray, float]:
        """
        Résout le système par élimination de Gauss
        Retourne (solution, temps_execution)
        """
        if self.matrix_A is None or self.vector_b is None:
            raise ValueError("Matrice et vecteur non chargés")
            
        start_time = time.time()
        
        n = len(self.matrix_A)
        # Créer la matrice augmentée
        augmented = np.column_stack((self.matrix_A.copy(), self.vector_b.copy()))
        
        # Élimination vers le bas
        for i in range(n):
            # Trouver le pivot maximal
            max_row = i
            for k in range(i + 1, n):
                if abs(augmented[k, i]) > abs(augmented[max_row, i]):
                    max_row = k
            
            # Échanger les lignes
            augmented[[i, max_row]] = augmented[[max_row, i]]
            
            # Vérifier si le pivot est nul
            if abs(augmented[i, i]) < 1e-10:
                raise ValueError("Matrice singulière détectée")
            
            # Éliminer les éléments sous le pivot
            for k in range(i + 1, n):
                factor = augmented[k, i] / augmented[i, i]
                augmented[k, i:] -= factor * augmented[i, i:]
        
        # Substitution arrière
        x = np.zeros(n)
        for i in range(n - 1, -1, -1):
            x[i] = (augmented[i, -1] - np.dot(augmented[i, i+1:n], x[i+1:n])) / augmented[i, i]
        
        execution_time = time.time() - start_time
        
        return x, execution_time
    
    def jacobi_method(self, max_iterations: int = 1000, tolerance: float = 1e-6) -> Tuple[np.ndarray, float, List[float]]:
        """
        Résout le système par la méthode de Jacobi
        Retourne (solution, temps_execution, historique_erreurs)
        """
        if self.matrix_A is None or self.vector_b is None:
            raise ValueError("Matrice et vecteur non chargés")
            
        start_time = time.time()
        
        n = len(self.matrix_A)
        x = np.zeros(n)
        x_new = np.zeros(n)
        error_history = []
        
        for iteration in range(max_iterations):
            for i in range(n):
                sum_term = np.dot(self.matrix_A[i, :], x) - self.matrix_A[i, i] * x[i]
                x_new[i] = (self.vector_b[i] - sum_term) / self.matrix_A[i, i]
            
            # Calculer l'erreur
            error = np.linalg.norm(x_new - x)
            error_history.append(error)
            
            if error < tolerance:
                break
                
            x = x_new.copy()
        
        execution_time = time.time() - start_time
        
        return x_new, execution_time, error_history
    
    def gauss_seidel_method(self, max_iterations: int = 1000, tolerance: float = 1e-6) -> Tuple[np.ndarray, float, List[float]]:
        """
        Résout le système par la méthode de Gauss-Seidel
        Retourne (solution, temps_execution, historique_erreurs)
        """
        if self.matrix_A is None or self.vector_b is None:
            raise ValueError("Matrice et vecteur non chargés")
            
        start_time = time.time()
        
        n = len(self.matrix_A)
        x = np.zeros(n)
        error_history = []
        
        for iteration in range(max_iterations):
            x_old = x.copy()
            
            for i in range(n):
                sum_term = np.dot(self.matrix_A[i, :], x) - self.matrix_A[i, i] * x[i]
                x[i] = (self.vector_b[i] - sum_term) / self.matrix_A[i, i]
            
            # Calculer l'erreur
            error = np.linalg.norm(x - x_old)
            error_history.append(error)
            
            if error < tolerance:
                break
        
        execution_time = time.time() - start_time
        
        return x, execution_time, error_history
    
    def calculate_determinant(self) -> float:
        """Calcule le déterminant de la matrice A"""
        if self.matrix_A is None:
            raise ValueError("Matrice non chargée")
        return np.linalg.det(self.matrix_A)
    
    def calculate_inverse(self) -> np.ndarray:
        """Calcule l'inverse de la matrice A"""
        if self.matrix_A is None:
            raise ValueError("Matrice non chargée")
        return np.linalg.inv(self.matrix_A)
    
    def calculate_eigenvalues(self) -> Tuple[np.ndarray, np.ndarray]:
        """Calcule les valeurs propres et vecteurs propres de la matrice A"""
        if self.matrix_A is None:
            raise ValueError("Matrice non chargée")
        eigenvalues, eigenvectors = np.linalg.eig(self.matrix_A)
        return eigenvalues, eigenvectors
    
    def compare_methods(self) -> dict:
        """Compare toutes les méthodes de résolution"""
        results = {}
        
        try:
            # Méthode de Gauss
            solution_gauss, time_gauss = self.gauss_elimination()
            results['Gauss'] = {
                'solution': solution_gauss,
                'time': time_gauss,
                'error': np.linalg.norm(np.dot(self.matrix_A, solution_gauss) - self.vector_b)
            }
        except Exception as e:
            results['Gauss'] = {'error': str(e)}
        
        try:
            # Méthode de Jacobi
            solution_jacobi, time_jacobi, errors_jacobi = self.jacobi_method()
            results['Jacobi'] = {
                'solution': solution_jacobi,
                'time': time_jacobi,
                'error': np.linalg.norm(np.dot(self.matrix_A, solution_jacobi) - self.vector_b),
                'iterations': len(errors_jacobi),
                'convergence_history': errors_jacobi
            }
        except Exception as e:
            results['Jacobi'] = {'error': str(e)}
        
        try:
            # Méthode de Gauss-Seidel
            solution_gs, time_gs, errors_gs = self.gauss_seidel_method()
            results['Gauss-Seidel'] = {
                'solution': solution_gs,
                'time': time_gs,
                'error': np.linalg.norm(np.dot(self.matrix_A, solution_gs) - self.vector_b),
                'iterations': len(errors_gs),
                'convergence_history': errors_gs
            }
        except Exception as e:
            results['Gauss-Seidel'] = {'error': str(e)}
        
        self.methods_results = results
        return results
    
    def plot_convergence(self, save_plot: bool = True):
        """Affiche la convergence des méthodes itératives"""
        if not self.methods_results:
            self.compare_methods()
        
        plt.figure(figsize=(10, 6))
        
        for method_name, result in self.methods_results.items():
            if 'convergence_history' in result:
                plt.semilogy(result['convergence_history'], 
                           label=f'{method_name} ({result["iterations"]} itérations)')
        
        plt.xlabel('Itération')
        plt.ylabel('Erreur (échelle log)')
        plt.title('Convergence des méthodes itératives')
        plt.legend()
        plt.grid(True, alpha=0.3)
        
        if save_plot:
            plt.savefig('convergence_plot.png', dpi=300, bbox_inches='tight')
        
        plt.show()
    
    def print_results(self):
        """Affiche les résultats de toutes les méthodes"""
        if not self.methods_results:
            self.compare_methods()
        
        print("\n" + "="*60)
        print("RÉSULTATS DE LA RÉSOLUTION DU SYSTÈME LINÉAIRE")
        print("="*60)
        
        for method_name, result in self.methods_results.items():
            print(f"\n{method_name}:")
            print("-" * 30)
            
            if 'error' in result and isinstance(result['error'], str):
                print(f"Erreur: {result['error']}")
            else:
                print(f"Solution: {result['solution']}")
                print(f"Temps d'exécution: {result['time']:.6f} secondes")
                print(f"Erreur résiduelle: {result['error']:.2e}")
                if 'iterations' in result:
                    print(f"Nombre d'itérations: {result['iterations']}")
        
        # Calculs matriciels
        print(f"\n{'='*60}")
        print("CALCULS MATRICIELS")
        print("="*60)
        
        try:
            det = self.calculate_determinant()
            print(f"Déterminant: {det:.6f}")
        except Exception as e:
            print(f"Déterminant: Erreur - {e}")
        
        try:
            inv = self.calculate_inverse()
            print(f"Inverse (première ligne): {inv[0]}")
        except Exception as e:
            print(f"Inverse: Erreur - {e}")
        
        try:
            eigenvals, _ = self.calculate_eigenvalues()
            print(f"Valeurs propres: {eigenvals}")
        except Exception as e:
            print(f"Valeurs propres: Erreur - {e}")


def create_sample_files():
    """Crée des fichiers d'exemple pour tester l'application"""
    
    # Système 3x3 bien conditionné
    A1 = np.array([[4, -1, 1], [2, 5, 2], [1, 2, 4]])
    b1 = np.array([7, 1, 3])
    
    with open('systeme_3x3.csv', 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([3, 4])  # dimensions
        for i in range(3):
            writer.writerow(list(A1[i]) + [b1[i]])
    
    # Système 4x4 pour tester les méthodes itératives
    A2 = np.array([[10, -1, 2, 0], [-1, 11, -1, 3], [2, -1, 10, -1], [0, 3, -1, 8]])
    b2 = np.array([6, 25, -11, 15])
    
    with open('systeme_4x4.csv', 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([4, 5])  # dimensions
        for i in range(4):
            writer.writerow(list(A2[i]) + [b2[i]])
    
    print("Fichiers d'exemple créés: systeme_3x3.csv et systeme_4x4.csv")


if __name__ == "__main__":
    # Créer des fichiers d'exemple
    create_sample_files()
    
    # Exemple d'utilisation
    solver = MatrixSolver()
    
    print("Chargement du système 3x3...")
    if solver.load_from_file('systeme_3x3.csv'):
        solver.print_results()
        solver.plot_convergence()
    else:
        print("Erreur lors du chargement du fichier")

