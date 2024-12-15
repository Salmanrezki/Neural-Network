import sys
import re
import matplotlib.pyplot as plt

def parse_training_log(file_path):
    """
    Parse le fichier contenant les résultats d'entraînement pour extraire les époques, erreurs et accuracy.
    """
    epochs = []
    errors = []
    accuracies = []
    
    with open(file_path, 'r') as f:
        count = 0  # Compteur pour les lignes valides
        for line in f:
        # Chercher une ligne correspondant à une époque
            match = re.search(r'Epoch (\d+)/\d+, Error: ([\d\.]+), Accuracy: ([\d\.]+)%', line)
            if match:
                epoch = int(match.group(1))
                error = float(match.group(2))
                accuracy = float(match.group(3))

                # Ajouter aux listes
                epochs.append(epoch)
                errors.append(error)
                accuracies.append(accuracy / 100.0)  # Convertir le pourcentage en décimal
            
                # Incrémenter le compteur
                count += 1

                # Arrêter après les 10 premières lignes valides
                if count >= 10:
                    break
                
    return epochs, errors, accuracies

def plot_training_results(epochs, errors, accuracies):
    """
    Génère deux graphiques : évolution de la perte et de l'accuracy.
    """
    # Graphique de la perte
    plt.figure(figsize=(10, 5))
    plt.plot(epochs, errors, marker='o', label='Erreur (Loss)')
    plt.title("Évolution de la perte pendant l'entraînement")
    plt.xlabel("Époques")
    plt.ylabel("Erreur (Loss)")
    plt.grid()
    plt.legend()
    plt.savefig("loss_graph.png")
    # plt.show()

    # Graphique de l'accuracy
    plt.figure(figsize=(10, 5))
    plt.plot(epochs, accuracies, marker='o', color='green', label='Accuracy')
    plt.title("Évolution de l'accuracy pendant l'entraînement")
    plt.xlabel("Époques")
    plt.ylabel("Accuracy")
    plt.grid()
    plt.legend()
    plt.savefig("accuracy_graph.png")
    # plt.show()

if __name__ == "__main__":
    # Vérifier que le fichier est passé en argument
    if len(sys.argv) != 2:
        print("Usage: python script.py <training_log_file>")
        sys.exit(1)

    # Extraire le chemin du fichier
    file_path = sys.argv[1]

    # Parser les données du fichier
    epochs, errors, accuracies = parse_training_log(file_path)

    # Générer les graphiques
    plot_training_results(epochs, errors, accuracies)
