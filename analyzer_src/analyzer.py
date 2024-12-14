import sys
import json
import numpy as np
import pickle
from scipy.signal import convolve2d

class NeuralNetwork:
    def __init__(self, layers, weights=None):
        """
        Initialise le réseau neuronal avec les couches et les poids.
        :param layers: Liste contenant le nombre de neurones par couche.
        :param weights: Dictionnaire contenant les poids des couches (optionnel).
        """
        self.layers = layers
        self.weights = weights or self._initialize_weights()

    def _initialize_weights(self):
        """
        Initialise les poids avec He initialization.
        """
        weights = {}
        for i in range(len(self.layers) - 1):
            weights[f"layer_{i}"] = np.random.randn(self.layers[i + 1], self.layers[i]) * np.sqrt(2 / self.layers[i])
        return weights

    @staticmethod
    def load(file_path):
        """
        Charge un réseau neuronal à partir d'un fichier JSON ou pickle.
        """
        try:
            with open(file_path, "rb") as f:
                return pickle.load(f)
        except (pickle.UnpicklingError, EOFError):
            try:
                with open(file_path, "r") as f:
                    data = json.load(f)
                    weights = {f"layer_{i}": np.array(w) for i, w in enumerate(data["weights"])}
                    return NeuralNetwork(data["layers"], weights)
            except json.JSONDecodeError:
                print(f"Erreur : Impossible de charger le fichier {file_path}. Format invalide.")
                sys.exit(84)
        except FileNotFoundError:
            print(f"Erreur : Fichier {file_path} introuvable.")
            sys.exit(84)

    def save(self, file_path):
        """
        Sauvegarde le réseau neuronal dans un fichier pickle.
        """
        with open(file_path, "wb") as f:
            pickle.dump(self, f)
        print(f"Réseau sauvegardé dans {file_path}")

    def predict(self, fen):
        """
        Prédit l'état d'un jeu à partir de la notation FEN, incluant le joueur actif.
        """
        input_vector = self.fen_to_input(fen)
        output = input_vector
        for i in range(len(self.layers) - 1):
            weights = self.weights[f"layer_{i}"]
            output = self._apply_activation(np.dot(weights, output))
        active_player = "White" if " w " in fen else "Black"
        return self.decode_output(output, active_player)

    def fen_to_input(self, fen):
        """
        Convertit une position FEN en un vecteur d'entrée normalisé.
        """
        piece_map = {
            'p': -1, 'r': -5, 'n': -3, 'b': -3, 'q': -9, 'k': -100,
            'P': 1, 'R': 5, 'N': 3, 'B': 3, 'Q': 9, 'K': 100, '.': 0
        }
        board = fen.split(" ")[0]
        vector = []
        for char in board:
            if char.isdigit():
                vector.extend([0] * int(char))
            elif char in piece_map:
                vector.append(piece_map[char])
        vector = np.array(vector)

        # Éviter la division par zéro lors de la normalisation
        max_abs_value = np.max(np.abs(vector))
        if max_abs_value == 0:
            return vector  # Si tout est zéro, on retourne le vecteur tel quel
        return vector / max_abs_value  # Normalisation


    def _apply_activation(self, vector):
        """
        Applique la fonction ReLU comme activation.
        """
        return np.maximum(0, vector)

    def _apply_activation_derivative(self, vector):
        """
        Applique la dérivée de la fonction ReLU.
        """
        return np.where(vector > 0, 1, 0)

    def decode_output(self, output, active_player):
        """
        Décode la sortie pour déterminer l'état du jeu, avec le joueur actif.
        """
        states = ["Nothing", "Check", "Stalemate", "Checkmate"]
        predicted_state = states[np.argmax(output)]
        if predicted_state in ["Check", "Checkmate"]:
            return f"{predicted_state} {active_player}"
        return predicted_state

    def train(self, training_data, epochs=10, learning_rate=0.01):
        """
        Entraîne le réseau neuronal.
        """
        for epoch in range(epochs):
            total_error = 0
            correct_predictions = 0  # Pour suivre les prédictions correctes
            for fen, expected_output in training_data:
                input_vector = self.fen_to_input(fen)
    
                if np.any(np.isnan(input_vector)):
                    print(f"Erreur : Vecteur d'entrée contient des NaN pour la FEN: {fen}")
                    sys.exit(84)
    
                output = input_vector
                activations = [input_vector]
    
                # Forward propagation
                for i in range(len(self.layers) - 1):
                    weights = self.weights[f"layer_{i}"]
                    output = self._apply_activation(np.dot(weights, output))
                    activations.append(output)
    
                # Calcul de l'erreur
                expected_vector = np.zeros(self.layers[-1])
                expected_vector[expected_output] = 1
                error = activations[-1] - expected_vector
                total_error += np.sum(error**2)
    
                # Vérifier si la prédiction est correcte
                if np.argmax(activations[-1]) == expected_output:
                    correct_predictions += 1
    
                # Backpropagation avec régularisation L2
                for i in reversed(range(len(self.layers) - 1)):
                    delta = error * self._apply_activation_derivative(activations[i + 1])
                    error = np.dot(self.weights[f"layer_{i}"].T, delta)
                    self.weights[f"layer_{i}"] -= learning_rate * (np.outer(delta, activations[i]) + 0.01 * self.weights[f"layer_{i}"])  # L2
    
            accuracy = correct_predictions / len(training_data)
            print(f"Epoch {epoch + 1}/{epochs}, Error: {total_error:.4f}, Accuracy: {accuracy:.2%}")


class ConvolutionalNeuralNetwork(NeuralNetwork):
    def __init__(self, input_shape, num_classes):
        """
        Initialise un réseau convolutif.
        :param input_shape: Tuple (channels, height, width).
        :param num_classes: Nombre de classes en sortie.
        """
        super().__init__([np.prod(input_shape), num_classes])
        self.input_shape = input_shape

    def _convolution(self, x, kernel, bias):
        """
        Effectue une convolution 2D.
        """
        return convolve2d(x, kernel, mode='valid') + bias

    def predict(self, fen):
        """
        Prédiction pour un réseau convolutif.
        """
        input_vector = self.fen_to_input(fen).reshape(self.input_shape)
        output = input_vector
        # Ajout d'un passage par une couche convolutive fictive
        kernel = np.random.randn(3, 3)  # Exemple de noyau
        bias = np.random.randn()
        output = self._convolution(output, kernel, bias)
        output = self._apply_activation(output.flatten())
        return self.decode_output(output, "White")  # Modification nécessaire pour inclure active_player dynamiquement

if __name__ == "__main__":
    def print_usage():
        print("USAGE")
        print("./my_torch_analyzer [--predict | --train [--save SAVEFILE]] LOADFILE FILE")

    if len(sys.argv) < 4:
        print_usage()
        sys.exit(84)

    mode = sys.argv[1]
    loadfile = sys.argv[2]
    file = sys.argv[3]

    if mode not in ["--predict", "--train"]:
        print_usage()
        sys.exit(84)

    nn = NeuralNetwork.load(loadfile)

    if mode == "--predict":
        with open(file, "r") as f:
            for line in f:
                fen = line.strip()
                prediction = nn.predict(fen)
                print(prediction)

    elif mode == "--train":
        label_mapping = {
            "Nothing": 0,
            "Check White": 1,
            "Check Black": 2,
            "Stalemate": 3,
            "Checkmate White": 4,
            "Checkmate Black": 5
        }

        with open(file, "r") as f:
            training_data = []
            for line in f:
                line = line.strip()
                # Extraction du FEN et de l'étiquette
                if "Check" in line or "Checkmate" in line:
                    fen_and_label = line.rsplit(" ", 2)
                    if len(fen_and_label) != 3:
                        print(f"Erreur : Ligne mal formatée -> {line}")
                        sys.exit(84)
                    fen = " ".join(fen_and_label[:-2])
                    label = " ".join(fen_and_label[-2:])
                else:
                    fen_and_label = line.rsplit(" ", 1)
                    if len(fen_and_label) != 2:
                        print(f"Erreur : Ligne mal formatée -> {line}")
                        sys.exit(84)
                    fen, label = fen_and_label

                # Vérification et mappage de l'étiquette
                if label in label_mapping:
                    mapped_label = label_mapping[label]
                else:
                    print(f"Erreur : Étiquette invalide -> {label}")
                    sys.exit(84)

                # Ajout des données d'entraînement
                training_data.append((fen, mapped_label))

            print(f"Nombre total d'exemples d'entraînement : {len(training_data)}")
            nn.train(training_data, epochs=100, learning_rate=0.001)
            save_path = sys.argv[5] if len(sys.argv) > 5 and sys.argv[4] == "--save" else loadfile
            nn.save(save_path)
