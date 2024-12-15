import re
import matplotlib.pyplot as plt
import os

def parse_training_log(file_path):
    """Parse les logs pour extraire epochs, loss et accuracy."""
    epochs, errors, accuracies = [], [], []
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip().replace('\t', ' ')
            print(f"Lecture ligne brute : {repr(line)}")
            match = re.search(r'Epoch\s+(\d+).+?Error:\s+([\d\.]+).+?Accuracy:\s+([\d\.]+)%', line)
            if match:
                print("Regex trouvé :", match.groups())
                epochs.append(int(match.group(1)))
                errors.append(float(match.group(2)))
                accuracies.append(float(match.group(3)) / 100.0)
            else:
                print("Aucune correspondance pour :", repr(line))
    return epochs, errors, accuracies

def compare_logs(log_dir):
    """Comparer plusieurs logs."""
    plt.figure(figsize=(10, 5))
    
    for log_file in os.listdir(log_dir):
        if log_file.endswith(".txt"):
            file_path = os.path.join(log_dir, log_file)
            print(f"Traitement du fichier : {file_path}")
            epochs, errors, _ = parse_training_log(file_path)
            if epochs and errors:
                plt.plot(epochs, errors, label=log_file.replace(".txt", ""))
            else:
                print(f"Aucune donnée valide trouvée dans {log_file}")
    
    plt.title("Comparaison des performances - Loss")
    plt.xlabel("Époques")
    plt.ylabel("Erreur (Loss)")
    plt.legend()
    plt.grid()
    plt.savefig("comparaison_loss.png")

if __name__ == "__main__":
    LOG_DIR = "training_logs"
    compare_logs(LOG_DIR)
