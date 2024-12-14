🧠 My_Torch - Générateur et Analyseur de Réseaux Neuronaux

📝 Description du Projet

    My_Torch est une solution basée sur les réseaux neuronaux 🧩, permettant d’analyser des parties d’échecs grâce à la notation FEN (Forsyth–Edwards Notation). Ce projet combine la génération de réseaux personnalisés et leur entraînement pour une analyse intelligente de positions d'échecs.

🎯 Objectifs

    Génération de réseaux neuronaux personnalisés et non entraînés.

    Entraînement efficace pour prédire l'état d'une partie d'échecs :

    Checkmate : Échec et mat, Check : Échec, Stalemate : Pat Nothing : Rien

    Fournir une solution robuste et réutilisable dans le domaine des échecs et au-delà.

⚙️ Prérequis

    Langages et Outils :

    Python 3.7+

    Utilitaire de compilation : make

    Bibliothèques Python nécessaires :

    numpy,
    pickle,
    scipy

👉 Installez-les avec la commande suivante :

    pip install numpy scipy

📁 Contenu du Projet

1️⃣ Générateur de Réseaux Neuronaux

    Fichier : my_torch_generator

    Fonctionnalité : Crée des réseaux neuronaux non entraînés basés sur des configurations définies par l'utilisateur.

    Produits générés : Fichiers .nn prêts pour l'entraînement.

📋 Exemple de configuration :

    basic_network.conf

2️⃣ Analyseur de Réseaux Neuronaux

    Fichier : my_torch_analyzer

    Modes :

    Train : Entraîne le réseau avec des données annotées.

    Predict : Effectue des prédictions sur des parties d’échecs.

🚀 Comment Utiliser

🔧 Compilation

    Pour commencer, compilez les outils avec la commande suivante :

    make

1️⃣ Génération d’un Réseau Neuronal

    Pour générer un réseau neuronal non entraîné à partir d’une configuration utilisateur :

    ./my_torch_generator basic_network.conf 1

    basic_network.conf : Fichier de configuration définissant la structure des couches.

    1 : Nombre de réseaux à générer.

    Un fichier nommé basic_network_1.nn sera créé. 🎉

2️⃣ Entraînement

    Pour entraîner un réseau neuronal avec des données annotées :

    ./my_torch_analyzer --train basic_network_1.nn training_data.txt --save my_torch_network_trained.nn

    basic_network_1.nn : Réseau généré à l’étape précédente.

    training_data.txt : Données d’entraînement (positions FEN + étiquettes).

    my_torch_network_trained.nn : Réseau entraîné sauvegardé.

3️⃣ Prédictions

    Pour effectuer des prédictions sur des positions d’échecs FEN :
    
    ./my_torch_analyzer --predict my_torch_network_trained.nn chessboards.txt
    
    my_torch_network_trained.nn : Réseau entraîné.
    
    chessboards.txt : Fichier contenant des positions FEN