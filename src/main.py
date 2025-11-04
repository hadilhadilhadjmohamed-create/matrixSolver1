import sys, os
import matplotlib.pyplot as plt
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from modules.matrix_solver import MatrixSolver, create_sample_files
from visualization import ASCIIVisualizer, AdvancedAnalyzer
from visualization.menu import create_interactive_menu


def plot_comparison(jacobi_errors, gs_errors):
    """Dessiner la courbe de convergence des 3 méthodes"""
    plt.figure(figsize=(8, 5))
    if jacobi_errors:
        plt.plot(range(1, len(jacobi_errors) + 1), jacobi_errors, label='Jacobi', marker='o')
    if gs_errors:
        plt.plot(range(1, len(gs_errors) + 1), gs_errors, label='Gauss-Seidel', marker='x')
    plt.yscale('log')
    plt.xlabel("Itérations")
    plt.ylabel("Erreur (log)")
    plt.title("Comparaison de convergence des méthodes itératives")
    plt.legend()
    plt.grid(True)
    plt.show()


def main():
    solver = MatrixSolver()
    
    print("="*60)
    print("LINEAR SYSTEM SOLVER AND ADVANCED MATRIX CALCULATIONS")
    print("="*60)

    while True:
        print("\n=== INTERACTIVE MENU ===")
        print("1. Load system from CSV file")
        print("2. Solve using Gauss")
        print("3. Solve using Jacobi")
        print("4. Solve using Gauss-Seidel")
        print("5. Compare all methods (with graph)")
        print("6. Advanced matrix analysis")
        print("7. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            filepath = input("Enter CSV file path: ")
            if os.path.exists(filepath):
                if solver.load_from_file(filepath):
                    print(f"System loaded from {filepath}")
                    print(f"Matrix size: {solver.matrix_A.shape[0]}x{solver.matrix_A.shape[1]}")
                else:
                    print("✗ Error loading the file")
            else:
                print("✗ File not found")

        elif choice == "2":
            if solver.matrix_A is None:
                print("✗ Please load a system first")
                continue
            solution, time_taken = solver.gauss_elimination()
            print(f"\n=== Gauss Solution === ({time_taken:.6f}s)")
            print(solution)

        elif choice == "3":
            if solver.matrix_A is None:
                print("✗ Please load a system first")
                continue
            max_iter = int(input("Max iterations (default 1000): ") or "1000")
            tol = float(input("Tolerance (default 1e-6): ") or "1e-6")
            solution, time_taken, errors = solver.jacobi_method(max_iter, tol)
            print(f"\n=== Jacobi Solution === ({time_taken:.6f}s, {len(errors)} iterations)")
            print(solution)
            ASCIIVisualizer.plot_convergence(errors, "Jacobi")

        elif choice == "4":
            if solver.matrix_A is None:
                print("✗ Please load a system first")
                continue
            max_iter = int(input("Max iterations (default 1000): ") or "1000")
            tol = float(input("Tolerance (default 1e-6): ") or "1e-6")
            solution, time_taken, errors = solver.gauss_seidel_method(max_iter, tol)
            print(f"\n=== Gauss-Seidel Solution === ({time_taken:.6f}s, {len(errors)} iterations)")
            print(solution)
            ASCIIVisualizer.plot_convergence(errors, "Gauss-Seidel")

        elif choice == "5":
            if solver.matrix_A is None:
                print("✗ Please load a system first")
                continue
            print("\n=== Comparing All Methods ===")
            gauss_sol, _ = solver.gauss_elimination()
            jacobi_sol, _, jacobi_err = solver.jacobi_method()
            gs_sol, _, gs_err = solver.gauss_seidel_method()
            print("Gauss solution:", gauss_sol)
            print("Jacobi solution:", jacobi_sol)
            print("Gauss-Seidel solution:", gs_sol)

            # 🔹 Appel pour afficher le graphique
            plot_comparison(jacobi_err, gs_err)

        elif choice == "6":
            if solver.matrix_A is None:
                print("✗ Please load a system first")
                continue
            AdvancedAnalyzer.analyze(solver.matrix_A)

        elif choice == "7":
            print("Exiting...")
            break

        else:
            print("✗ Invalid option, please choose 1-7")


if __name__ == "__main__":
    main()
