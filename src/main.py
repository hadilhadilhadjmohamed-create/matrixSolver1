import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from modules.matrix_solver import MatrixSolver, create_sample_files
from visualization import ASCIIVisualizer, AdvancedAnalyzer
from visualization.menu import create_interactive_menu

def main():
    solver = MatrixSolver()
    current_file = None
    
    print("="*60)
    print("SOLVEUR DE SYSTÈMES LINÉAIRES ET CALCUL MATRICIEL AVANCÉ")
    print("="*60)

    while True:
        print("\n=== MENU INTERACTIF ===")
        print("1. Charger un système depuis un fichier CSV")
        print("2. Résoudre par Gauss")
        print("3. Résoudre par Jacobi")
        print("4. Résoudre par Gauss-Seidel")
        print("5. Comparer toutes les méthodes")
        print("6. Analyser la matrice")
        print("7. Quitter")
        choix = input("Choisissez une option : ").strip()

        if choix == "1":
            filepath = input("Entrez le chemin du fichier CSV: ").strip()
            if os.path.exists(filepath):
                if solver.load_from_file(filepath):
                    current_file = filepath
                    print(f"✓ Système chargé depuis {filepath}")
                    print(f"Taille: {solver.matrix_A.shape[0]}x{solver.matrix_A.shape[1]}")
                else:
                    print("✗ Erreur lors du chargement du fichier")
            else:
                print("✗ Fichier non trouvé")
        
        elif choix == "2":
            if solver.matrix_A is None:
                print("✗ Veuillez d'abord charger un système")
                continue
            solution, time_taken = solver.gauss_elimination()
            print(f"\n=== Solution Gauss === ({time_taken:.6f}s)")
            print(solution)
        
        elif choix == "3":
            if solver.matrix_A is None:
                print("✗ Veuillez d'abord charger un système")
                continue
            max_iter = int(input("Nombre max d'itérations (défaut 1000): ") or "1000")
            tol = float(input("Tolérance (défaut 1e-6): ") or "1e-6")
            solution, time_taken, errors = solver.jacobi_method(max_iter, tol)
            print(f"\n=== Solution Jacobi === ({time_taken:.6f}s, {len(errors)} itérations)")
            print(solution)
            ASCIIVisualizer.plot_convergence_ascii(errors, "Jacobi")
        
        elif choix == "4":
            if solver.matrix_A is None:
                print("✗ Veuillez d'abord charger un système")
                continue
            max_iter = int(input("Nombre max d'itérations (défaut 1000): ") or "1000")
            tol = float(input("Tolérance (défaut 1e-6): ") or "1e-6")
            solution, time_taken, errors = solver.gauss_seidel_method(max_iter, tol)
            print(f"\n=== Solution Gauss-Seidel === ({time_taken:.6f}s, {len(errors)} itérations)")
            print(solution)
            ASCIIVisualizer.plot_convergence_ascii(errors, "Gauss-Seidel")
        
        elif choix == "5":
            if solver.matrix_A is None:
                print("✗ Veuillez d'abord charger un système")
                continue
            results = solver.compare_methods()
            ASCIIVisualizer.create_comparison_table(results)
            AdvancedAnalyzer.print_error_estimates(solver.matrix_A, results, solver.vector_b)
        
        elif choix == "6":
            if solver.matrix_A is None:
                print("✗ Veuillez d'abord charger un système")
                continue
            AdvancedAnalyzer.print_matrix_analysis(solver.matrix_A)
            ASCIIVisualizer.plot_matrix_structure(solver.matrix_A, "Matrice A")
        
        elif choix == "7":
            print("Merci d'avoir utilisé le solveur de systèmes linéaires!")
            break
        
        else:
            print("✗ Option invalide, veuillez choisir entre 1 et 7")
        
        input("\nAppuyez sur Entrée pour continuer...")

if __name__ == "__main__":
    main()
