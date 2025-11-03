"""
Script de nettoyage pour supprimer les fichiers temporaires créés lors des tests
"""

import os


def cleanup_test_files():
    """Supprime les fichiers de test temporaires"""
    test_files = [
        'test_mal_conditionne.csv',
        'test_diagonal.csv', 
        'test_tridiagonal.csv',
        'convergence_plot.png'
    ]
    
    print("Nettoyage des fichiers temporaires...")
    
    for file in test_files:
        if os.path.exists(file):
            try:
                os.remove(file)
                print(f"✓ {file} supprimé")
            except Exception as e:
                print(f"✗ Erreur lors de la suppression de {file}: {e}")
        else:
            print(f"- {file} n'existe pas")
    
    print("Nettoyage terminé!")


if __name__ == "__main__":
    cleanup_test_files()

