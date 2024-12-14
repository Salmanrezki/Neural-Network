My_Torch

Description du Projet

My_Torch est une application personnalisée de réseaux neuronaux conçue pour analyser des échiquiers en utilisant la notation FEN (Forsyth–Edwards Notation). Ce projet se compose de deux outils principaux : un générateur de réseaux neuronaux et un analyseur de parties d'échecs.

Objectifs

Générer des réseaux neuronaux à partir de configurations définies par l'utilisateur.
Entraîner les réseaux neuronaux pour prédire l'état d'une partie d'échecs : Checkmate, Check, Stalemate, ou Nothing.
Fournir des résultats optimisés grâce à des techniques d'entraînement efficaces et une documentation complète.

Contenu du Projet

Générateur de Réseaux Neuronaux (my_torch_generator)

Permet de créer des réseaux neuronaux basés sur une configuration donnée.
Les fichiers générés sont des réseaux non entraînés prêts à être utilisés dans le processus d'entraînement.

Analyseur (my_torch_analyzer)

Mode train : Entraîne un réseau neuronal sur des données d'échecs annotées.
Mode predict : Effectue des prédictions sur des échiquiers donnés.

Prérequis

Python 3.7+

Bibliothèques Python nécessaires :

numpy
pickle
scipy

pip install numpy scipy

Pour compiler les binaires :

make

Exécution

1. Génération d'un Réseau Neuronal

Pour générer un réseau neuronal non entraîné à partir d'un fichier de configuration :

./my_torch_generator basic_network.conf 1

basic_network.conf : Fichier définissant la structure des couches du réseau.

1 : Nombre de réseaux à générer.

Un fichier basic_network_1.nn sera créé.

2. Entraînement

Pour entraîner un réseau neuronal avec des données d'entraînement :

./my_torch_analyzer --train basic_network_1.nn training_data.txt --save my_torch_network_trained.nn

basic_network_1.nn : Réseau non entraîné généré précédemment.
training_data.txt : Fichier contenant des positions FEN et leurs étiquettes associées.
my_torch_network_trained.nn : Fichier où le réseau entraîné sera sauvegardé.

3. Prédictions

Pour effectuer des prédictions sur un fichier d'échiquiers FEN :

./my_torch_analyzer --predict my_torch_network_trained.nn chessboards.txt

my_torch_network_trained.nn : Réseau entraîné.
chessboards.txt : Liste des positions FEN.
