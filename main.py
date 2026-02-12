from preprocessing import read_text_file, clean_text, get_all_files
from parser import parse_logs, log_statistics, summarize_logs
import json
import os

# Créer dossier output s'il n'existe pas
if not os.path.exists("output"):
    os.makedirs("output")

# 1. Récupérer tous les fichiers du dossier data
files = get_all_files("data")

for file in files:
    print(f"\nTraitement du fichier : {file}")

    # 2. Lecture
    text = read_text_file(file)
    if not text:
        continue

    # 3. Nettoyage
    cleaned_text = clean_text(text)

    # 4. Parsing
    parsed_logs = parse_logs(cleaned_text)

    # 5. Statistiques
    stats = log_statistics(parsed_logs)
    print(f"Statistiques : {stats}")

    # 6. Résumé automatique
    summary = summarize_logs(parsed_logs)
    print("\n---- Résumé automatique ----")
    print(summary)

    # 6. Sauvegarder JSON
    output_file = os.path.join("output", os.path.basename(file).replace(".log", ".json").replace(".txt", ".json"))
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(parsed_logs, f, indent=4)

    print(f"JSON généré : {output_file}, nombre de logs : {len(parsed_logs)}")