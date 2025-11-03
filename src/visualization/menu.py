from .ascii_visualizer import ASCIIVisualizer
from .advanced_analyzer import AdvancedAnalyzer
from .solver import Solver
from .csv_loader import CSVLoader

def create_interactive_menu():
    visualizer = ASCIIVisualizer()
    analyzer = AdvancedAnalyzer()
    solver = Solver()
    loader = CSVLoader()

    # Exemple par défaut
    matrix = [
        [4, -1, 0],
        [-1, 4, -1],
        [0, -1, 3]
    ]
    vector = [15, 10, 10]

    while True:
        print("\n=== MENU INTERACTIF ===")
        print("1. Afficher la matrice")
        print("2. Analyser la matrice")
        print("3. Résoudre le système avec NumPy")
        print("4. Résoudre le système avec Gauss")
        print("5. Résoudre le système avec Jacobi")
        print("6. Charger matrice depuis CSV")
        print("7. Quitter")
        choix = input("Choisissez une option : ")

        if choix == "1":
            visualizer.display_matrix(matrix, title="Matrice A")
            visualizer.display_vector(vector, title="Vecteur b")
        elif choix == "2":
            analyzer.analyze(matrix)
        elif choix == "3":
            x = solver.solve_numpy(matrix, vector)
            if x:
                visualizer.display_vector(x, title="Solution NumPy")
        elif choix == "4":
            x = solver.solve_gauss(matrix, vector)
            if x:
                visualizer.display_vector(x, title="Solution Gauss")
        elif choix == "5":
            x = solver.solve_jacobi(matrix, vector)
            if x:
                visualizer.display_vector(x, title="Solution Jacobi")
        elif choix == "6":
            path = input("Chemin du fichier CSV : ").strip()
            mtx, vec = loader.load_matrix_vector(path)
            if mtx and vec:
                matrix, vector = mtx, vec
                print("✅ Matrice et vecteur chargés depuis CSV.")
        elif choix == "7":
            print("Au revoir 👋")
            break
        else:
            print("⚠️ Option invalide, veuillez réessayer.")
