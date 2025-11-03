"""
Module de visualisation ASCII pour la convergence des méthodes itératives
"""

import numpy as np
import matplotlib.pyplot as plt
from typing import List, Dict


class ASCIIVisualizer:
    """Classe pour créer des visualisations ASCII dans la console"""
    
    @staticmethod
    def plot_convergence_ascii(error_history: List[float], method_name: str, width: int = 60, height: int = 20):
        """
        Crée un graphique ASCII de la convergence
        
        Args:
            error_history: Liste des erreurs à chaque itération
            method_name: Nom de la méthode
            width: Largeur du graphique en caractères
            height: Hauteur du graphique en caractères
        """
        if not error_history:
            print(f"Aucune donnée de convergence pour {method_name}")
            return
        
        print(f"\n{method_name} - Graphique de convergence ASCII:")
        print("=" * (width + 10))
        
        # Normaliser les données
        max_error = max(error_history)
        min_error = min(error_history)
        
        # Créer la grille
        grid = [[' ' for _ in range(width)] for _ in range(height)]
        
        # Dessiner les axes
        for i in range(height):
            grid[i][0] = '|'
        for j in range(width):
            grid[height-1][j] = '-'
        
        # Dessiner les points de données
        for i, error in enumerate(error_history):
            if i >= width:
                break
            
            # Convertir l'erreur en position Y (échelle log)
            if error > 0:
                log_error = np.log10(error)
                log_max = np.log10(max_error)
                log_min = np.log10(min_error) if min_error > 0 else log_max - 10
                
                y_pos = int((log_max - log_error) / (log_max - log_min) * (height - 2))
                y_pos = max(0, min(height - 2, y_pos))
                
                grid[height - 2 - y_pos][i + 1] = '*'
        
        # Afficher le graphique
        for row in grid:
            print(''.join(row))
        
        print(f"Erreur min: {min_error:.2e}, Erreur max: {max_error:.2e}")
        print(f"Itérations: {len(error_history)}")
    
    @staticmethod
    def create_comparison_table(results: Dict):
        """Crée un tableau de comparaison ASCII des méthodes"""
        print("\n" + "="*80)
        print("TABLEAU DE COMPARAISON DES MÉTHODES")
        print("="*80)
        
        # En-têtes
        print(f"{'Méthode':<15} {'Temps (s)':<12} {'Erreur':<15} {'Itérations':<12}")
        print("-" * 80)
        
        for method_name, result in results.items():
            if 'error' in result and isinstance(result['error'], str):
                print(f"{method_name:<15} {'ERREUR':<12} {result['error']:<15} {'N/A':<12}")
            else:
                time_str = f"{result['time']:.6f}"
                error_str = f"{result['error']:.2e}"
                iterations_str = str(result.get('iterations', 'N/A'))
                
                print(f"{method_name:<15} {time_str:<12} {error_str:<15} {iterations_str:<12}")
    
    @staticmethod
    def plot_matrix_structure(matrix: np.ndarray, title: str = "Structure de la matrice"):
        """Affiche la structure d'une matrice en ASCII"""
        print(f"\n{title}:")
        print("-" * 40)
        
        n, m = matrix.shape
        
        # Créer une représentation simplifiée
        for i in range(min(n, 10)):  # Limiter à 10 lignes
            row_str = ""
            for j in range(min(m, 20)):  # Limiter à 20 colonnes
                if abs(matrix[i, j]) > 1e-10:
                    row_str += "█"
                else:
                    row_str += " "
            print(row_str)
        
        if n > 10 or m > 20:
            print(f"... (matrice {n}x{m})")
    
    @staticmethod
    def create_error_analysis(results: Dict):
        """Crée une analyse d'erreur détaillée"""
        print("\n" + "="*60)
        print("ANALYSE D'ERREUR DÉTAILLÉE")
        print("="*60)
        
        for method_name, result in results.items():
            if 'error' in result and isinstance(result['error'], str):
                continue
            
            print(f"\n{method_name}:")
            print("-" * 30)
            
            # Calculer l'erreur relative si possible
            if 'solution' in result:
                solution = result['solution']
                residual = np.linalg.norm(solution)
                if residual > 0:
                    relative_error = result['error'] / residual
                    print(f"Erreur absolue: {result['error']:.2e}")
                    print(f"Erreur relative: {relative_error:.2e}")
                else:
                    print(f"Erreur absolue: {result['error']:.2e}")
            
            # Analyse de convergence
            if 'convergence_history' in result:
                history = result['convergence_history']
                if len(history) > 1:
                    convergence_rate = history[-1] / history[-2] if history[-2] > 0 else 0
                    print(f"Taux de convergence final: {convergence_rate:.4f}")
                    
                    # Classification de la convergence
                    if convergence_rate < 0.1:
                        print("Convergence: Très rapide")
                    elif convergence_rate < 0.5:
                        print("Convergence: Rapide")
                    elif convergence_rate < 0.9:
                        print("Convergence: Modérée")
                    else:
                        print("Convergence: Lente")


class AdvancedAnalyzer:
    """Classe pour des analyses avancées des systèmes linéaires"""
    
    @staticmethod
    def analyze_matrix_properties(matrix: np.ndarray) -> Dict:
        """Analyse les propriétés d'une matrice"""
        properties = {}
        
        # Conditionnement
        properties['condition_number'] = np.linalg.cond(matrix)
        
        # Déterminant
        properties['determinant'] = np.linalg.det(matrix)
        
        # Rang
        properties['rank'] = np.linalg.matrix_rank(matrix)
        
        # Valeurs propres
        eigenvals = np.linalg.eigvals(matrix)
        properties['eigenvalues'] = eigenvals
        properties['spectral_radius'] = np.max(np.abs(eigenvals))
        
        # Classification
        if properties['condition_number'] < 10:
            properties['condition'] = "Bien conditionnée"
        elif properties['condition_number'] < 1000:
            properties['condition'] = "Modérément conditionnée"
        else:
            properties['condition'] = "Mal conditionnée"
        
        return properties
    
    @staticmethod
    def print_matrix_analysis(matrix: np.ndarray):
        """Affiche l'analyse de la matrice"""
        properties = AdvancedAnalyzer.analyze_matrix_properties(matrix)
        
        print("\n" + "="*50)
        print("ANALYSE DE LA MATRICE")
        print("="*50)
        
        print(f"Taille: {matrix.shape[0]}x{matrix.shape[1]}")
        print(f"Déterminant: {properties['determinant']:.6f}")
        print(f"Rang: {properties['rank']}")
        print(f"Nombre de conditionnement: {properties['condition_number']:.2e}")
        print(f"Condition: {properties['condition']}")
        print(f"Rayon spectral: {properties['spectral_radius']:.6f}")
        
        print(f"\nValeurs propres:")
        for i, val in enumerate(properties['eigenvalues']):
            print(f"  λ{i+1} = {val:.6f}")
    
    @staticmethod
    def estimate_solution_error(matrix: np.ndarray, solution: np.ndarray, 
                              vector_b: np.ndarray, method_name: str) -> Dict:
        """Estime l'erreur sur la solution"""
        # Erreur résiduelle
        residual = np.dot(matrix, solution) - vector_b
        residual_norm = np.linalg.norm(residual)
        
        # Estimation de l'erreur relative
        condition_number = np.linalg.cond(matrix)
        relative_error_estimate = condition_number * residual_norm / np.linalg.norm(vector_b)
        
        return {
            'residual_norm': residual_norm,
            'relative_error_estimate': relative_error_estimate,
            'condition_number': condition_number,
            'method': method_name
        }
    
    @staticmethod
    def print_error_estimates(matrix: np.ndarray, results: Dict, vector_b: np.ndarray):
        """Affiche les estimations d'erreur pour toutes les méthodes"""
        print("\n" + "="*60)
        print("ESTIMATIONS D'ERREUR SUR LA SOLUTION")
        print("="*60)
        
        for method_name, result in results.items():
            if 'solution' in result:
                error_est = AdvancedAnalyzer.estimate_solution_error(
                    matrix, result['solution'], vector_b, method_name
                )
                
                print(f"\n{method_name}:")
                print("-" * 30)
                print(f"Norme du résidu: {error_est['residual_norm']:.2e}")
                print(f"Estimation erreur relative: {error_est['relative_error_estimate']:.2e}")
                print(f"Nombre de conditionnement: {error_est['condition_number']:.2e}")
                
                # Interprétation
                if error_est['relative_error_estimate'] < 1e-10:
                    print("Qualité: Excellente")
                elif error_est['relative_error_estimate'] < 1e-6:
                    print("Qualité: Très bonne")
                elif error_est['relative_error_estimate'] < 1e-3:
                    print("Qualité: Bonne")
                else:
                    print("Qualité: Médiocre")


def create_interactive_menu():
    """Crée un menu interactif pour l'utilisateur"""
    print("\n" + "="*60)
    print("MENU INTERACTIF - SOLVEUR DE SYSTÈMES LINÉAIRES")
    print("="*60)
    print("1. Charger un système depuis un fichier")
    print("2. Résoudre par méthode de Gauss")
    print("3. Résoudre par méthode de Jacobi")
    print("4. Résoudre par méthode de Gauss-Seidel")
    print("5. Comparer toutes les méthodes")
    print("6. Analyser les propriétés de la matrice")
    print("7. Visualiser la convergence (ASCII)")
    print("8. Créer des fichiers d'exemple")
    print("9. Quitter")
    print("="*60)
    
    return input("Choisissez une option (1-9): ").strip()


if __name__ == "__main__":
    # Test des fonctionnalités de visualisation
    print("Test du module de visualisation ASCII")
    
    # Données d'exemple
    error_history = [1.0, 0.5, 0.25, 0.125, 0.0625, 0.03125]
    
    ASCIIVisualizer.plot_convergence_ascii(error_history, "Test")
    
    # Test du tableau de comparaison
    test_results = {
        'Gauss': {'time': 0.001, 'error': 1e-12, 'iterations': 'N/A'},
        'Jacobi': {'time': 0.05, 'error': 1e-6, 'iterations': 15},
        'Gauss-Seidel': {'time': 0.03, 'error': 1e-8, 'iterations': 8}
    }
    
    ASCIIVisualizer.create_comparison_table(test_results)

