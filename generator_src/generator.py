import json
import random
import sys
import os


class NeuralNetwork:
    def __init__(self, layers):
        """
        Initialise le réseau neuronal.
        :param layers: Liste contenant le nombre de neurones par couche.
        """
        self.layers = layers
        self.weights = self._initialize_weights()

    def _initialize_weights(self):
        """
        Génère des poids aléatoires pour le réseau.
        :return: Liste des matrices de poids entre chaque couche.
        """
        weights = []
        for i in range(len(self.layers) - 1):
            layer_weights = [
                [random.uniform(-1, 1) for _ in range(self.layers[i])]
                for _ in range(self.layers[i + 1])
            ]
            weights.append(layer_weights)
        return weights

    def save(self, file_path):
        """
        Sauvegarde la structure et les poids du réseau dans un fichier JSON.
        :param file_path: Chemin du fichier de sortie.
        """
        network_data = {
            "layers": self.layers,
            "weights": self.weights,
        }
        with open(file_path, "w") as f:
            json.dump(network_data, f, indent=4)
        print(f"Réseau sauvegardé dans {file_path}")


def generate_network(config_file, output_prefix, count):
    """
    Génère plusieurs réseaux neuronaux à partir d'un fichier de configuration.
    :param config_file: Chemin du fichier de configuration.
    :param output_prefix: Préfixe du fichier de sauvegarde.
    :param count: Nombre de réseaux à générer.
    """
    try:
        with open(config_file, "r") as f:
            config = json.load(f)

        layers = config.get("layers")
        if not layers or len(layers) < 2:
            print(f"Erreur : La configuration dans {config_file} doit contenir au moins une couche d'entrée et une couche de sortie.")
            sys.exit(84)

        for i in range(count):
            network = NeuralNetwork(layers)
            file_name = f"{output_prefix}_{i + 1}.nn"
            network.save(file_name)

    except FileNotFoundError:
        print(f"Erreur : Fichier de configuration {config_file} introuvable.")
        sys.exit(84)
    except Exception as e:
        print(f"Erreur : {e}")
        sys.exit(84)


def print_usage():
    """
    Affiche l'utilisation du script.
    """
    print("USAGE")
    print("./my_torch_generator config_file_1 nb_1 [config_file_2 nb_2...]")
    print("\nDESCRIPTION")
    print("config_file_i\tConfiguration file containing description of a neural network we want to generate.")
    print("nb_i\t\tNumber of neural networks to generate based on the configuration file.")


if __name__ == "__main__":
    if len(sys.argv) < 3 or len(sys.argv) % 2 != 1:
        print_usage()
        sys.exit(84)

    args = sys.argv[1:]
    for i in range(0, len(args), 2):
        config_file = args[i]
        try:
            count = int(args[i + 1])
            output_prefix = os.path.splitext(config_file)[0]
            generate_network(config_file, output_prefix, count)
        except ValueError:
            print(f"Erreur : nb_i doit être un entier valide. Argument reçu : {args[i + 1]}")
            sys.exit(84)
