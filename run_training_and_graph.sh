#!/bin/bash

# Définir les variables
TRAIN_COMMAND="./my_torch_analyzer --train basic_network_1.nn training_data.txt --save my_torch_network_trained.nn"
LOG_FILE="training_log.txt"  # Fichier où sera redirigée la sortie
GRAPH_SCRIPT="Graph.py"  # Script Python pour générer les graphiques

# Étape 1 : Lancer l'entraînement et rediriger la sortie
echo "Lancement de l'entraînement..."
$TRAIN_COMMAND > $LOG_FILE 2>&1

# Vérifier si l'entraînement s'est bien terminé
if [ $? -ne 0 ]; then
    echo "Erreur pendant l'entraînement. Consultez le fichier $LOG_FILE pour plus de détails."
    exit 1
fi
echo "Entraînement terminé. Sortie enregistrée dans $LOG_FILE."

# Étape 2 : Lancer le script de génération de graphiques
echo "Génération des graphiques..."
python $GRAPH_SCRIPT $LOG_FILE

# Vérifier si les graphiques ont été générés avec succès
if [ $? -ne 0 ]; then
    echo "Erreur pendant la génération des graphiques."
    exit 1
fi
echo "Graphiques générés avec succès : loss_graph.png et accuracy_graph.png."
