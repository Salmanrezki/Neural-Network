♟️ My_Torch - Analyseur et Générateur de Réseaux Neuronaux
📜 Description du Projet
My_Torch est une solution complète basée sur les réseaux neuronaux 🎛️, permettant d'analyser des parties d'échecs grâce à la notation FEN (Forsyth–Edwards Notation). Ce projet combine génération de réseaux personnalisés et analyse intelligente de positions d'échecs.

🎯 Objectifs
Génération personnalisée de réseaux neuronaux non entraînés.
Entraînement efficace pour prédire l'état d'une partie d'échecs :
Checkmate (échec et mat)
Check (échec)
Stalemate (pat)
Nothing (rien).
Fournir une solution robuste et réutilisable dans le domaine des échecs et au-delà.
🔧 Prérequis
Langages et outils nécessaires
Python 3.7+ 📦
Utilitaire de compilation : make
Bibliothèques Python
numpy
pickle
scipy
Installez-les avec :

bash
Copy code
pip install numpy scipy
📂 Contenu du Projet
🛠 Générateur de Réseaux Neuronaux
Fichier : my_torch_generator

Génère des réseaux neuronaux personnalisés à partir d'une configuration utilisateur.
Produit des fichiers .nn prêts pour l'entraînement.
Exemple de configuration : basic_network.conf

🧠 Analyseur de Réseaux Neuronaux
Fichier : my_torch_analyzer

Mode train : Entraîne le réseau avec des données annotées.
Mode predict : Prédit les états de parties d'échecs.
🚀 Comment Utiliser
Compilation
Pour commencer, compilez les outils :

bash
Copy code
make
1️⃣ Génération d'un Réseau Neuronal
Pour générer un réseau neuronal non entraîné :

bash
Copy code
./my_torch_generator basic_network.conf 1
🗂️ basic_network.conf : Fichier de configuration définissant la structure des couches.
1 : Nombre de réseaux à générer.
Un fichier nommé basic_network_1.nn sera créé. 🎉

2️⃣ Entraînement
Pour entraîner un réseau neuronal :

bash
Copy code
./my_torch_analyzer --train basic_network_1.nn training_data.txt --save my_torch_network_trained.nn
basic_network_1.nn : Réseau généré à l'étape précédente.
training_data.txt : Données d'entraînement (positions FEN + étiquettes).
my_torch_network_trained.nn : Réseau entraîné sauvegardé.
3️⃣ Prédictions
Pour effectuer des prédictions sur des positions d'échecs :

bash
Copy code
./my_torch_analyzer --predict my_torch_network_trained.nn chessboards.txt
my_torch_network_trained.nn : Réseau entraîné.
chessboards.txt : Fichier contenant des positions FEN.
