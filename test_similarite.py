"""Lancer avec python test_similarite.py depuis le dossier du projet."""
from pathlib import Path
import pandas as pd
import numpy as np
from recommendation import preparer_joueurs, recommend_players

racine = Path(__file__).resolve().parent
df = pd.read_csv(racine / "data/fifa_clean.csv")
profils = pd.read_csv(racine / "models/similarite.csv")
data = preparer_joueurs(df, profils)
assert data["ID"].is_unique
for joueur in data.itertuples():
    resultats = recommend_players(data, joueur.ID, 20_000_000, 5)
    assert 0 < len(resultats) <= 5
    assert joueur.ID not in resultats.ID.values
    assert resultats.eur_value.between(1, 20_000_000).all()
    assert resultats.GK.eq(joueur.GK).all()
    assert resultats.Similarite.between(0, 100).all()
    assert resultats.Meme_cluster.is_monotonic_decreasing
    familles = [f for f in ["GK", "DEF", "MID", "ATT"] if getattr(joueur, f)]
    assert resultats[familles].any(axis=1).all()
    for _, groupe in resultats.groupby("Meme_cluster"):
        assert groupe.Distance.is_monotonic_increasing

assert recommend_players(data, 20801, 0).empty
for identifiant, budget in [(-1, 20_000_000), (20801, -1), (20801, np.nan)]:
    try:
        recommend_players(data, identifiant, budget)
    except ValueError:
        continue
    raise AssertionError("Entrée invalide acceptée")
print("Tests réussis pour", len(data), "joueurs et les cas limites.")
