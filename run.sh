#!/bin/bash

# Assurez-vous que le script s'arrête en cas d'erreur
set -e

# Étape 1 : Générer un réseau non entraîné
echo "Génération d'un réseau non entraîné..."
./my_torch_generator basic_network.conf 1
echo "Réseau généré : basic_network_1.nn"

# Étape 2 : Entraîner le réseau avec des données d'entraînement
echo "Entraînement du réseau avec les données..."
./my_torch_analyzer --train basic_network_1.nn training_data.txt --save my_torch_network_trained.nn
echo "Réseau entraîné sauvegardé : my_torch_network_trained.nn"

# Étape 3 : Tester le réseau avec des données de test
echo "Test du réseau avec des positions FEN..."
./my_torch_analyzer --predict my_torch_network_trained.nn chessboards.txt | head -n 5

echo "Tests terminés."
