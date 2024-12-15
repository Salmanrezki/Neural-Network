# Rapport de Comparaison des Performances

## Hyperparamètres testés

| Fichier de Log       | Epochs | Learning Rate |
|----------------------|--------|---------------|
| log_lr0.0001_epoch10.txt | 10 | 0.0001 |
| log_lr0.0001_epoch20.txt | 20 | 0.0001 |
| log_lr0.0001_epoch30.txt | 30 | 0.0001 |
| log_lr0.001_epoch10.txt | 10 | 0.001 |
| log_lr0.001_epoch20.txt | 20 | 0.001 |
| log_lr0.001_epoch30.txt | 30 | 0.001 |
| log_lr0.01_epoch10.txt | 10 | 0.01 |
| log_lr0.01_epoch20.txt | 20 | 0.01 |
| log_lr0.01_epoch30.txt | 30 | 0.01 |

---

## Graphiques des Performances

![Graphique](./loss_graph.png)

![Graphique](./accuracy_graph.png)

![Graphique](./comparison_loss.png)


---

## Observations

1. Le learning rate influence la convergence : un faible learning rate ralentit l'apprentissage mais offre une meilleure stabilité.
2. L'augmentation du nombre d'époques améliore la précision mais entraîne un risque de surapprentissage.
