# Smart Football Scout · Mounir
Clustering et recommandation sur le fichier commun FIFA 18. Le module fonctionne sans Streamlit.

## Essai local
Ouvrir un terminal dans le dossier où se trouve recommendation.py. Avec Python 3.11 ou 3.12, exécuter les deux commandes suivantes.

```bash
python -m pip install -r requirements_module.txt
python test_similarite.py
```

Les profils sont déjà calculés. Pour les reproduire, ouvrir les deux notebooks dans VS Code ou Jupyter et exécuter les cellules dans l’ordre.

1. **Mounir_Clustering.ipynb** compare K-means, ses initialisations et DBSCAN. Il produit quatre graphiques et trois tableaux de résultats.
2. **Mounir_Optimisation.ipynb** compare 21 configurations, teste la stabilité et sauvegarde les profils, les modèles, les scores de validation et de test et deux graphiques.

Les six graphiques sont dans figures/clustering/. Le modèle et les scalers sont dans models/clustering_model.joblib (export scikit-learn 1.8.0). Le moteur utilise models/similarite.csv et data/fifa_clean.csv, reliés par ID.

## Exemple Python depuis la racine du module
```python
import pandas as pd
from recommendation import preparer_joueurs, recommend_players
donnees = pd.read_csv("data/fifa_clean.csv")
profils = pd.read_csv("models/similarite.csv")
joueurs = preparer_joueurs(donnees, profils)
resultats = recommend_players(joueurs, 20801, 20_000_000, n=5)
print(resultats[["name", "eur_value", "Similarite"]])
```

Pour Cristiano Ronaldo avec 20 M€, le premier résultat attendu est K. Volland à 19 M€. L’indice sur 100 mesure une proximité statistique. La priorité va au même cluster puis à la distance minimale, dans les familles de postes compatibles.

## Dépôt partagé
Sur la branche de Mounir, copier les fichiers dans les répertoires correspondants du projet, sans créer de sous-projet Mounir_Clustering. Conserver data/fifa_clean.csv et requirements.txt de l’équipe. Le fichier requirements_module.txt sert à l’essai autonome. Si les données communes changent, relancer les deux notebooks. La page d’El Mahjoub utilise recommendation.py à la racine et models/similarite.csv. Lui transmettre les deux ensemble après toute modification.
