import re

# Regex principale pour le format standard : 2026-02-12 10:00:01 ERROR Message
log_pattern = re.compile(
    r'(?P<timestamp>\d{4}-\d{2}-\d{2}\s\d{2}:\d{2}:\d{2})\s'
    r'(?P<level>ERROR|WARN|INFO)\s'
    r'(?P<message>.*)'
)

# Regex alternative pour d'autres formats si besoin
alt_pattern = re.compile(
    r'(?P<level>ERROR|WARN|INFO)\s\[(?P<timestamp>\d{4}-\d{2}-\d{2}\s\d{2}:\d{2}:\d{2})\]\s(?P<message>.*)'
)

def parse_logs(text):
    """
    Transforme le texte nettoyé en liste de dictionnaires
    """
    logs = []

    for line in text.split("\n"):
        match = log_pattern.match(line)
        if not match:
            match = alt_pattern.match(line)
        if match:
            logs.append(match.groupdict())

    return logs

def log_statistics(logs):
    """
    Calcule le nombre de ERROR, WARN, INFO
    """
    stats = {"ERROR": 0, "WARN": 0, "INFO": 0}
    for log in logs:
        level = log.get("level")
        if level in stats:
            stats[level] += 1
    return stats

def summarize_logs(logs):
    """
    Crée un résumé textuel simple des logs
    """
    stats = log_statistics(logs)
    summary = f"Résumé des logs : {stats['ERROR']} ERROR, {stats['WARN']} WARN, {stats['INFO']} INFO.\n"

    # Ajouter les messages d'erreur critiques
    error_messages = [log['message'] for log in logs if log['level'] == 'ERROR']
    if error_messages:
        summary += "Messages ERROR critiques :\n"
        for msg in error_messages:
            summary += f"- {msg}\n"
    
    return summary