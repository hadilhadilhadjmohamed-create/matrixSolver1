
import os
import subprocess
from github import Github

# === CONFIGURATION ===
GITHUB_TOKEN = "TON_TOKEN_GITHUB_ICI"  # ⚠️ Mets ici ton token GitHub
USERNAME = "TON_NOM_UTILISATEUR_GITHUB"  # ⚠️ Mets ton nom d'utilisateur GitHub

# === CREATION DU PROJET ===
def create_project_structure(project_name):
    print(f"📁 Création de la structure pour {project_name}...")
    os.makedirs(f"{project_name}/src", exist_ok=True)
    os.makedirs(f"{project_name}/tests", exist_ok=True)
    os.makedirs(f"{project_name}/data", exist_ok=True)
    os.makedirs(f"{project_name}/docs", exist_ok=True)
    os.makedirs(f"{project_name}/notebooks", exist_ok=True)

    with open(f"{project_name}/README.md", "w") as f:
        f.write(f"# {project_name}\n\nProjet Python généré automatiquement.\n")

    with open(f"{project_name}/.gitignore", "w") as f:
        f.write("__pycache__/\n*.pyc\n.env\n.venv\n*.log\ndata/\n")

    with open(f"{project_name}/requirements.txt", "w") as f:
        f.write("# requirements\n")

    with open(f"{project_name}/setup.py", "w") as f:
        f.write(f"""from setuptools import setup, find_packages

setup(
    name="{project_name}",
    version="0.1.0",
    packages=find_packages(where="src"),
    package_dir={{"": "src"}},
)
""")

    with open(f"{project_name}/src/main.py", "w") as f:
        f.write(f"""def main():
    print("Hello from {project_name}!")

if __name__ == "__main__":
    main()
""")

# === INITIALISATION GIT ===
def init_git_repo(project_name):
    print("🔧 Initialisation du dépôt Git...")
    cwd = os.getcwd()
    os.chdir(project_name)
    subprocess.run(["git", "init"], check=True)
    subprocess.run(["git", "add", "."], check=True)
    subprocess.run(["git", "commit", "-m", "Initial commit"], check=True)
    os.chdir(cwd)

# === CREATION DU REPO GITHUB ===
def create_github_repo(project_name):
    print("🌐 Création du dépôt GitHub...")
    g = Github(GITHUB_TOKEN)
    user = g.get_user()
    repo = user.create_repo(project_name)
    print(f"✅ Repository GitHub créé : {repo.html_url}")
    return repo.html_url

# === PUSH VERS GITHUB ===
def push_to_github(project_name, repo_url):
    print("🚀 Push du projet sur GitHub...")
    cwd = os.getcwd()
    os.chdir(project_name)

    subprocess.run(["git", "remote", "add", "origin", f"https://github.com/{USERNAME}/{project_name}.git"], check=True)
    subprocess.run(["git", "branch", "-M", "main"], check=True)
    subprocess.run(["git", "push", "-u", "origin", "main"], check=True)

    os.chdir(cwd)
    print("✅ Projet poussé sur GitHub avec succès !")

# === MAIN ===
def main():
    project_name = input("Nom du projet : ").strip()
    if not project_name:
        print("❌ Nom de projet invalide.")
        return

    create_project_structure(project_name)
    init_git_repo(project_name)
    create_github_repo(project_name)
    push_to_github(project_name, f"https://github.com/{USERNAME}/{project_name}.git")

if __name__ == "__main__":
    main()
