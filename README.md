# CC2_Mahamane_Korobara
Projet d'école : prédiction de la pluie du lendemain à Bamako avec Python.
# Va-t-il pleuvoir demain à Bamako ?

Projet réalisé dans le cadre du cours **Culture digitale : Programmation Python** (1ACI Génie informatique).

## Objectif

Le but est de savoir, à partir des mesures météo d'une journée, s'il pleuvra le lendemain (au moins 1 mm de précipitations).

## Données

- **Source** : [Open-Meteo](https://open-meteo.com/), API d'archive, données de réanalyse ERA5-Land (licence CC BY 4.0).
- **Lieu** : Bamako, Mali (12,62° N, 7,98° O).
- **Période** : du 1er janvier 2015 au 31 décembre 2025, soit 4 018 jours.
- **Variables** : température max et min, précipitations, humidité, pression, vent max.

Ce ne sont pas des mesures directes d'une station au sol, mais des valeurs reconstituées par un modèle à partir d'observations.

## Méthode

1. **Nettoyage** : vérification des valeurs manquantes et des doublons (aucune trouvée).
2. **Cible** : on crée la colonne « pluie demain », égale à 1 si la pluie du lendemain est d'au moins 1 mm, sinon 0.
3. **Analyse** : graphiques de la pluie par mois, et comparaison de l'humidité et de la pression selon la pluie du lendemain.
4. **Modèles** : une référence qui répond toujours « pas de pluie », puis deux modèles de machine learning, KNN et SVM (scikit-learn).
5. **Découpage** : les années anciennes servent à l'apprentissage, les 804 derniers jours au test.

## Résultats

| Modèle | Exactitude | Jours de pluie détectés |
|---|---|---|
| Référence (toujours « non ») | 78 % | 0 % |
| KNN | 83 % | 67 % |
| SVM (classes équilibrées) | 83 % | 91 % |

Les deux modèles battent la référence, mais la référence ne détecte aucune pluie. Le SVM détecte la plupart des jours de pluie, au prix de fausses alertes (environ 4 alertes sur 10 sont fausses).

## Contenu du dépôt

- `Projet_pluie_Bamako.ipynb` : notebook complet (chargement, analyse, modèles, sauvegarde).
- `open-meteo-bamako.csv` : données utilisées.
- `modele_pluie_bamako.joblib` : modèle SVM entraîné, créé par le notebook.
- `interface_pluie.py` : interface Tkinter qui charge le modèle et prédit à partir de six mesures du jour.

## Lancer le projet

1. Installer les bibliothèques : `pip install pandas scikit-learn matplotlib joblib`.
2. Ouvrir et exécuter le notebook jusqu'à la fin : il crée le fichier `.joblib`.
3. Lancer l'interface : `python interface_pluie.py`.

Tous les fichiers doivent être dans le même dossier.

## Limites

- Données reconstituées par un modèle, pas mesurées par une station.
- Un seul lieu et une prédiction à un jour d'avance.
- Des variables utiles comme la couverture nuageuse ne sont pas dans les données.
