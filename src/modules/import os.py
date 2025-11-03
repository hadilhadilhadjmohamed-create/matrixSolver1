import os

# === Nom du projet ===
project_name = input("Nom du projet Python : ").strip()
if not project_name:
    print("❌ Nom du projet invalide.")
    exit()

# === Structure du projet ===
structure = {
    "docs": [
        "architecture.md",
        "user_stories.md",
        "sprint_backlog.md",
        "meeting_notes/daily_scrum_exemple.md"
    ],
    "src": [
        "__init__.py",
        "main.py",
        "modules/__init__.py",
        "modules/data_processing.py",
        "modules/models.py",
        "modules/utils.py",
        "config/__init__.py",
        "config/settings.py"
    ],
    "tests": [
        "__init__.py",
        "test_data_processing.py",
        "test_models.py"
    ],
    "data/raw": ["input.csv"],
    "data/processed": ["cleaned.csv"],
    "notebooks": ["exploration.ipynb"]
}

# === Fichiers racine ===
root_files = {
    ".gitignore": """# Environnements et caches
venv/
__pycache__/
*.pyc
.env
.ipynb_checkpoints/
data/raw/
data/processed/
""",
    "requirements.txt": "# Exemple :\nnumpy\npandas\npytest\n",
    "README.md": f"# 🐍 Projet Python : {project_name}\n\n"
                 "## 🎯 Objectif\nDécris ici l’objectif du projet.\n\n"
                 "## 🚀 Installation\n```bash\npip install -r requirements.txt\n```\n\n"
                 "## ▶️ Exécution\n```bash\npython src/main.py\n```\n",
    ".env": "# Variables d'environnement (ne pas versionner)\n",
    "LICENSE": "MIT License\n\nCopyright (c) 2025",
    "setup.py": f"""from setuptools import setup, find_packages

setup(
    name="{project_name}",
    version="0.1.0",
    packages=find_packages(where="src"),
    package_dir={{"":"src"}},
    install_requires=[],
)
"""
}

# === Création des dossiers et fichiers ===
base_path = os.path.join(os.getcwd(), project_name)
os.makedirs(base_path, exist_ok=True)

for folder, files in structure.items():
    for file in files:
        file_path = os.path.join(base_path, folder, file)
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write("")

for file_name, content in root_files.items():
    with open(os.path.join(base_path, file_name), "w", encoding="utf-8") as f:
        f.write(content)

print(f"\n✅ Structure du projet '{project_name}' créée avec succès !")
print(f"📁 Chemin : {base_path}")