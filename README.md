# Solveur de Systèmes Linéaires et Calcul Matriciel Avancé

## Description

Cette application Python permet de résoudre des systèmes linéaires de la forme **Ax = b** en utilisant plusieurs méthodes numériques et d'effectuer des calculs matriciels avancés.

## Fonctionnalités

### Méthodes de résolution
- **Méthode de Gauss** (élimination directe)
- **Méthode de Jacobi** (itérative)
- **Méthode de Gauss-Seidel** (itérative)

### Calculs matriciels
- Calcul du déterminant
- Calcul de l'inverse
- Calcul des valeurs propres et vecteurs propres
- Analyse du conditionnement de la matrice

### Visualisation et analyse
- Graphiques ASCII de convergence dans la console
- Comparaison des performances (temps, précision)
- Estimation d'erreur sur la solution
- Analyse des propriétés de la matrice

## Installation

1. Clonez ou téléchargez les fichiers du projet
2. Installez les dépendances :
```bash
pip install -r requirements.txt
```

## Utilisation

### Mode interactif
```bash
python main.py
```

### Mode démonstration
```bash
python main.py --demo
```

### Utilisation programmatique
```python
from matrix_solver import MatrixSolver

# Créer un solveur
solver = MatrixSolver()

# Charger un système depuis un fichier
solver.load_from_file('mon_systeme.csv')

# Résoudre par différentes méthodes
solution_gauss, time_gauss = solver.gauss_elimination()
solution_jacobi, time_jacobi, errors = solver.jacobi_method()

# Comparer toutes les méthodes
results = solver.compare_methods()
```

## Format des fichiers d'entrée

### Format CSV
```csv
3,4
4,-1,1,7
2,5,2,1
1,2,4,3
```

### Format TXT
```
3 4
4 -1 1 7
2 5 2 1
1 2 4 3
```

**Explication :**
- Première ligne : dimensions (n, n+1) où n est la taille de la matrice
- Lignes suivantes : coefficients de la matrice augmentée [A|b]

## Structure du projet

```
├── main.py              # Interface utilisateur principale
├── matrix_solver.py     # Classe principale de résolution
├── visualization.py     # Visualisation ASCII et analyses
├── requirements.txt     # Dépendances Python
└── README.md           # Documentation
```

## Exemples de fichiers

L'application peut créer automatiquement des fichiers d'exemple :
- `systeme_3x3.csv` : Système 3x3 bien conditionné
- `systeme_4x4.csv` : Système 4x4 pour tester les méthodes itératives

## Fonctionnalités avancées

### Visualisation ASCII
- Graphiques de convergence dans la console
- Tableaux de comparaison formatés
- Représentation de la structure des matrices

### Analyse d'erreur
- Estimation de l'erreur relative sur la solution
- Analyse du conditionnement
- Classification de la qualité des résultats

### Gestion des erreurs
- Détection des matrices singulières
- Gestion des problèmes de convergence
- Messages d'erreur informatifs

## Compétences développées

- Manipulation des matrices avec NumPy
- Implémentation d'algorithmes numériques
- Gestion des erreurs et stabilité numérique
- Structuration du code en modules
- Interface utilisateur interactive
- Visualisation de données

## Extensions possibles

- Méthodes de factorisation (LU, Cholesky)
- Méthodes de Krylov (CG, GMRES)
- Résolution de systèmes surdéterminés
- Interface graphique avec tkinter/PyQt
- Export des résultats en différents formats

