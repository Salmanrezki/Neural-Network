#!/bin/bash

# Configurations d'hyperparamètres à tester
LEARNING_RATES=(0.0001 0.001 0.01)
EPOCHS=(10 20 30)
GRAPH_SCRIPT="Graph_hyperparam.py"

LOG_DIR="training_logs"
mkdir -p $LOG_DIR

for LR in "${LEARNING_RATES[@]}"; do
    for EPOCH in "${EPOCHS[@]}"; do
        OUTPUT_NETWORK="my_torch_network_trained_lr${LR}_epoch${EPOCH}.nn"
        LOG_FILE="${LOG_DIR}/log_lr${LR}_epoch${EPOCH}.txt"
        ../my_torch_analyzer --train basic_network_1.nn \
                             ../training_data.txt \
                             --epochs $EPOCH --lr $LR \
                             --save $OUTPUT_NETWORK \
                             > $LOG_FILE 2>&1
    done
done

echo "Génération des graphiques..."
python $GRAPH_SCRIPT $LOG_FILE

# Vérifier si les graphiques ont été générés avec succès
if [ $? -ne 0 ]; then
    echo "Erreur pendant la génération des graphiques."
    exit 1
fi
echo "Graphiques générés avec succès : comparaison_loss.png."
