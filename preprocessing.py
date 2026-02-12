import re
import os

def read_text_file(filepath):
    """
    Lit un fichier texte ou log et retourne son contenu
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            content = file.read()
        return content
    except Exception as e:
        print(f"Erreur lors de la lecture du fichier {filepath} : {e}")
        return None

def clean_text(text):
    """
    Nettoie le texte :
    - Supprime lignes vides et lignes de commentaires
    - Supprime caractères spéciaux inutiles
    - Uniformise les espaces
    """
    lines = [line.strip() for line in text.split("\n") if line.strip() != "" and not line.strip().startswith("#")]

    cleaned_lines = []
    for line in lines:
        # Supprimer caractères spéciaux sauf : - . et espaces
        line = re.sub(r'[^\w\s\-\:\.\[\]]', '', line)
        # Remplacer plusieurs espaces par un seul
        line = re.sub(r'\s+', ' ', line)
        cleaned_lines.append(line)

    return "\n".join(cleaned_lines)

def get_all_files(folder="data"):
    """
    Retourne la liste de tous les fichiers .txt et .log dans le dossier
    """
    return [os.path.join(folder, f) for f in os.listdir(folder) if f.endswith(('.txt', '.log'))]