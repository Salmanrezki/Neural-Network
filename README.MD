♟️ My_Torch - Analyseur et Générateur de Réseaux Neuronaux

📜 Description du Projet

My_Torch est une application personnalisée de réseaux neuronaux 🎛️ conçue pour analyser des échiquiers en utilisant la notation FEN (Forsyth–Edwards Notation). 

Ce projet comprend deux outils principaux :

🛠️ Générateur de réseaux neuronaux

🧠 Analyseur de parties d'échecs

🎯 Objectifs

🚀 Générer des réseaux neuronaux à partir de configurations définies par l'utilisateur.

🎓 Entraîner ces réseaux pour prédire l'état d'une partie d'échecs :

Checkmate
Check
Stalemate
Nothing

✨ Fournir des résultats optimisés et reproductibles grâce à des techniques avancées.

📂 Contenu du Projet

🛠️ Générateur de Réseaux Neuronaux (my_torch_generator)

Génère des réseaux neuronaux basés sur des fichiers de configuration utilisateur.

Produit des réseaux non entraînés, prêts pour le processus d'entraînement.

🧠 Analyseur (my_torch_analyzer)
Mode train : Entraîne un réseau neuronal avec des données annotées.
Mode predict : Effectue des prédictions sur des échiquiers.
🔧 Prérequis
Langage et outils
Python 3.7+
Utilitaires pour compiler : make
📦 Bibliothèques nécessaires
numpy
pickle
scipy
Pour installer les dépendances :

pip install numpy scipy
⚙️ Instructions
Compilation
Avant de commencer, compilez les scripts pour créer les exécutables :

make
Exécution
1️⃣ Génération d'un Réseau Neuronal
Pour créer un réseau neuronal non entraîné :

./my_torch_generator basic_network.conf 1
🗂️ basic_network.conf : Fichier définissant la structure du réseau.
1 : Nombre de réseaux à générer.
Un fichier nommé basic_network_1.nn sera créé. 📁

2️⃣ Entraînement
Pour entraîner le réseau avec des données d'échecs :

./my_torch_analyzer --train basic_network_1.nn training_data.txt --save my_torch_network_trained.nn
basic_network_1.nn : Réseau généré à l'étape précédente.
training_data.txt : Fichier contenant les positions FEN et leurs étiquettes.
my_torch_network_trained.nn : Réseau entraîné sauvegardé ici.
3️⃣ Prédictions
Pour effectuer des prédictions sur des échiquiers :

./my_torch_analyzer --predict my_torch_network_trained.nn chessboards.txt
my_torch_network_trained.nn : Réseau entraîné.
chessboards.txt : Positions d'échecs en notation FEN.
Exemple de sortie :

Check Black
Stalemate
Checkmate White
Nothing
Check White
