"""
Script de test complet pour le solveur de systèmes linéaires
Démontre toutes les fonctionnalités de l'application
"""

import numpy as np
from matrix_solver import MatrixSolver
from visualization import ASCIIVisualizer, AdvancedAnalyzer


def test_all_features():
    """Test complet de toutes les fonctionnalités"""
    print("="*80)
    print("TEST COMPLET DU SOLVEUR DE SYSTÈMES LINÉAIRES")
    print("="*80)
    
    # Test 1: Système bien conditionné
    print("\n1. TEST AVEC SYSTÈME BIEN CONDITIONNÉ")
    print("-" * 50)
    
    solver1 = MatrixSolver()
    if solver1.load_from_file('systeme_3x3.csv'):
        print("✓ Système 3x3 chargé avec succès")
        
        # Comparer toutes les méthodes
        results1 = solver1.compare_methods()
        
        # Afficher les résultats
        ASCIIVisualizer.create_comparison_table(results1)
        
        # Analyse de la matrice
        AdvancedAnalyzer.print_matrix_analysis(solver1.matrix_A)
        
        # Visualisation ASCII
        print("\nVisualisation ASCII de la convergence:")
        for method_name, result in results1.items():
            if 'convergence_history' in result:
                ASCIIVisualizer.plot_convergence_ascii(
                    result['convergence_history'], method_name
                )
    
    # Test 2: Système pour méthodes itératives
    print("\n\n2. TEST AVEC SYSTÈME POUR MÉTHODES ITÉRATIVES")
    print("-" * 50)
    
    solver2 = MatrixSolver()
    if solver2.load_from_file('systeme_4x4.csv'):
        print("✓ Système 4x4 chargé avec succès")
        
        # Comparer toutes les méthodes
        results2 = solver2.compare_methods()
        
        # Afficher les résultats
        ASCIIVisualizer.create_comparison_table(results2)
        
        # Analyse d'erreur détaillée
        ASCIIVisualizer.create_error_analysis(results2)
        
        # Estimations d'erreur
        AdvancedAnalyzer.print_error_estimates(
            solver2.matrix_A, results2, solver2.vector_b
        )
    
    # Test 3: Test des calculs matriciels individuels
    print("\n\n3. TEST DES CALCULS MATRICIELS INDIVIDUELS")
    print("-" * 50)
    
    solver3 = MatrixSolver()
    if solver3.load_from_file('systeme_3x3.csv'):
        try:
            det = solver3.calculate_determinant()
            print(f"✓ Déterminant calculé: {det:.6f}")
            
            inv = solver3.calculate_inverse()
            print(f"✓ Inverse calculée (première ligne): {inv[0]}")
            
            eigenvals, eigenvecs = solver3.calculate_eigenvalues()
            print(f"✓ Valeurs propres: {eigenvals}")
            
        except Exception as e:
            print(f"✗ Erreur dans les calculs matriciels: {e}")
    
    # Test 4: Test de robustesse avec matrice mal conditionnée
    print("\n\n4. TEST DE ROBUSTESSE - MATRICE MAL CONDITIONNÉE")
    print("-" * 50)
    
    # Créer une matrice mal conditionnée
    A_bad = np.array([[1, 1], [1, 1.0001]])
    b_bad = np.array([2, 2.0001])
    
    # Sauvegarder temporairement
    with open('test_mal_conditionne.csv', 'w') as f:
        f.write("2,3\n")
        f.write("1,1,2\n")
        f.write("1,1.0001,2.0001\n")
    
    solver4 = MatrixSolver()
    if solver4.load_from_file('test_mal_conditionne.csv'):
        print("✓ Matrice mal conditionnée chargée")
        
        # Analyser les propriétés
        AdvancedAnalyzer.print_matrix_analysis(solver4.matrix_A)
        
        # Tester la résolution
        try:
            results4 = solver4.compare_methods()
            ASCIIVisualizer.create_comparison_table(results4)
        except Exception as e:
            print(f"✗ Problème de résolution: {e}")
    
    # Test 5: Performance et précision
    print("\n\n5. TEST DE PERFORMANCE ET PRÉCISION")
    print("-" * 50)
    
    solver5 = MatrixSolver()
    if solver5.load_from_file('systeme_4x4.csv'):
        # Test avec différentes tolérances
        tolerances = [1e-3, 1e-6, 1e-9]
        
        for tol in tolerances:
            print(f"\nTest avec tolérance {tol}:")
            try:
                solution_j, time_j, errors_j = solver5.jacobi_method(tolerance=tol)
                solution_gs, time_gs, errors_gs = solver5.gauss_seidel_method(tolerance=tol)
                
                print(f"  Jacobi: {len(errors_j)} itérations, {time_j:.6f}s")
                print(f"  Gauss-Seidel: {len(errors_gs)} itérations, {time_gs:.6f}s")
                
            except Exception as e:
                print(f"  Erreur avec tolérance {tol}: {e}")
    
    print("\n" + "="*80)
    print("TESTS TERMINÉS - TOUTES LES FONCTIONNALITÉS TESTÉES")
    print("="*80)


def create_additional_test_cases():
    """Crée des cas de test supplémentaires"""
    print("\nCréation de cas de test supplémentaires...")
    
    # Système diagonal (convergence rapide)
    A_diag = np.array([[5, 0, 0], [0, 3, 0], [0, 0, 2]])
    b_diag = np.array([10, 6, 4])
    
    with open('test_diagonal.csv', 'w') as f:
        f.write("3,4\n")
        for i in range(3):
            f.write(f"{A_diag[i,0]},{A_diag[i,1]},{A_diag[i,2]},{b_diag[i]}\n")
    
    # Système tridiagonal
    A_tri = np.array([[2, -1, 0], [-1, 2, -1], [0, -1, 2]])
    b_tri = np.array([1, 0, 1])
    
    with open('test_tridiagonal.csv', 'w') as f:
        f.write("3,4\n")
        for i in range(3):
            f.write(f"{A_tri[i,0]},{A_tri[i,1]},{A_tri[i,2]},{b_tri[i]}\n")
    
    print("✓ Cas de test supplémentaires créés:")
    print("  - test_diagonal.csv (matrice diagonale)")
    print("  - test_tridiagonal.csv (matrice tridiagonale)")


if __name__ == "__main__":
    # Créer des cas de test supplémentaires
    create_additional_test_cases()
    
    # Lancer les tests complets
    test_all_features()
    
    print("\nPour tester l'interface interactive, lancez:")
    print("python main.py")

