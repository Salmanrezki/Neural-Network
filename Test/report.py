def generate_markdown_report(output_path, logs, graphs):
    """
    Génère un rapport Markdown à partir des données d'entraînement et des graphiques.
    :param output_path: Chemin du fichier Markdown.
    :param logs: Liste des logs analysés.
    :param graphs: Liste des chemins des graphiques générés.
    """
    with open(output_path, "w") as f:
        f.write("# Rapport de Comparaison des Performances\n\n")
        f.write("## Hyperparamètres testés\n\n")
        f.write("| Fichier de Log       | Epochs | Learning Rate |\n")
        f.write("|----------------------|--------|---------------|\n")
        for log in logs:
            # Hypothèse : Les informations sur les hyperparamètres sont incluses dans les noms des fichiers
            f.write(f"| {log['file']} | {log['epochs']} | {log['lr']} |\n")

        f.write("\n---\n\n")
        f.write("## Graphiques des Performances\n\n")
        for graph in graphs:
            f.write(f"![Graphique](./{graph})\n\n")

        f.write("\n---\n\n")
        f.write("## Observations\n\n")
        f.write("1. Le learning rate influence la convergence : un faible learning rate ralentit l'apprentissage mais offre une meilleure stabilité.\n")
        f.write("2. L'augmentation du nombre d'époques améliore la précision mais entraîne un risque de surapprentissage.\n")

if __name__ == "__main__":
    LOG_DIR = "./training_logs"

    # Exemple fictif : logs analysés
    logs = [
        {"file": "log_lr0.0001_epoch10.txt", "epochs": 10, "lr": 0.0001},
        {"file": "log_lr0.0001_epoch20.txt", "epochs": 20, "lr": 0.0001},
        {"file": "log_lr0.0001_epoch30.txt", "epochs": 30, "lr": 0.0001},
        {"file": "log_lr0.001_epoch10.txt", "epochs": 10, "lr": 0.001},
        {"file": "log_lr0.001_epoch20.txt", "epochs": 20, "lr": 0.001},
        {"file": "log_lr0.001_epoch30.txt", "epochs": 30, "lr": 0.001},
        {"file": "log_lr0.01_epoch10.txt", "epochs": 10, "lr": 0.01},
        {"file": "log_lr0.01_epoch20.txt", "epochs": 20, "lr": 0.01},
        {"file": "log_lr0.01_epoch30.txt", "epochs": 30, "lr": 0.01},
    ]
    # Graphiques générés
    graphs = ["loss_graph.png", "accuracy_graph.png", "comparison_loss.png"]

    # Générer le rapport Markdown
    generate_markdown_report("report.md", logs, graphs)

    print("Rapports générés : report.md")
