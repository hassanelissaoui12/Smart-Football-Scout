# Smart Football Scout

Application Streamlit en français pour explorer 1 000 joueurs de FIFA 18. Les valeurs sont celles du jeu et ne représentent pas les prix de transfert actuels.

## Lancer le projet

Environnement testé sous Windows avec Python 3.14. Depuis la racine du dépôt dans PowerShell, créer l’environnement si nécessaire puis lancer l’application.

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m streamlit run app.py
```

Ouvrir [l’accueil](http://localhost:8501). Les fichiers de données et les modèles nécessaires sont inclus. Les notebooks servent à reproduire les expériences.

## Démonstration

| Page | Exemple | Résultat attendu |
| --- | --- | --- |
| Recherche · Hassan | Attaquant, budget de 20 M€ | Profils compatibles triés par potentiel décroissant, hors valeurs inconnues |
| Similaires · Mounir | Cristiano Ronaldo, budget de 20 M€ | K. Volland à 19 M€ en tête |
| Évaluation · Hassan et Mahjoub | Conserver les valeurs initiales et cliquer sur « Analyser le joueur » | Attaquant, 38,29 M€ |

Le budget saisi en millions est converti en euros pour les filtres. Un joueur polyvalent peut correspondre à plusieurs postes. Les alternatives sont classées par groupe puis par distance. L’indice de similarité ne représente pas une probabilité.

## Modèles et limites

- **Classification** — Le fichier de Hassan a été exporté avec scikit-learn 1.9.1. Avec la version 1.10.0 du projet, le premier calcul réentraîne en mémoire sa forêt aléatoire avec les paramètres et le découpage de [classification.ipynb](notebooks/classification.ipynb).
- **Recommandation** — Les profils normalisés de [Mounir](README_Clustering.md) sont associés aux joueurs par ID. Après modification du jeu de données, recalculer les profils avant de relancer le serveur.
- **Régression** — Le [modèle V3](notebooks/Mahjoub_Regression_V3.ipynb) utilise âge, niveau général, potentiel, finition et défense globale. Le tacle debout sert séparément à la classification. Les notes générales des joueurs d’apprentissage vont de 77 à 94. Les estimations en dehors de cet intervalle sont incertaines. Le même échantillon de test a servi aux comparaisons successives.

## Vérifier l’intégration

```powershell
.venv\Scripts\python.exe test_app.py
.venv\Scripts\python.exe test_similarite.py
```

Le premier test couvre la navigation, les résultats et les saisies invalides. Le second contrôle les recommandations pour chaque joueur ainsi que les cas limites.
