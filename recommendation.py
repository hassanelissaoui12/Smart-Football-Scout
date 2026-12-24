"""Moteur de la page Joueurs similaires. Le budget est exprimé en euros."""
import numpy as np
import pandas as pd

# Mêmes familles de postes que dans player_search.py
FAMILLES = {
    "GK": ["gk"],
    "DEF": ["cb", "lb", "rb", "lcb", "rcb", "lwb", "rwb"],
    "MID": ["cm", "cam", "cdm", "lm", "rm", "lcm", "rcm", "lam", "ram", "ldm", "rdm"],
    "ATT": ["st", "cf", "lw", "rw", "ls", "rs", "lf", "rf"]
}

CHAMP = ["pac", "sho", "pas", "dri", "def", "phy"]
GARDIENS = ["gk_diving", "gk_handling", "gk_kicking", "gk_positioning", "gk_reflexes"]


def profils_standardises(joueurs, variables, matrice):
    """Conserver les coordonnées du modèle et le numéro du cluster par ID."""
    profils = joueurs[["ID", "Cluster"]].reset_index(drop=True).copy()
    for i, variable in enumerate(variables):
        profils["z_" + variable] = matrice[:, i]
    return profils


def preparer_joueurs(df, profils):
    if len(df) != len(profils) or set(df.ID) != set(profils.ID):
        raise ValueError("Les ID ont changé. Relancez le notebook 03.")
    data = df.merge(profils, on="ID", validate="one_to_one").copy()
    for famille, postes in FAMILLES.items():
        colonnes = ["prefers_" + poste for poste in postes]
        data[famille] = data[colonnes].any(axis=1)
    return data


def recommend_players(df, player_id, budget, n=5):
    """Exclure la référence, respecter le budget et privilégier son cluster."""
    if not np.isfinite(budget) or budget < 0 or n < 1:
        raise ValueError("Budget ou nombre de résultats invalide.")
    selection = df[df["ID"] == player_id]
    if selection.empty:
        raise ValueError("Joueur introuvable.")
    joueur = selection.iloc[0]

    # Un joueur polyvalent peut appartenir à plusieurs familles.
    familles = [f for f in FAMILLES if joueur[f]]
    candidats = df[
        (df["ID"] != player_id)
        & (df["GK"] == joueur["GK"])
        & df[familles].any(axis=1)
        & (df["eur_value"] > 0)
        & (df["eur_value"] <= budget)
    ].copy()

    # Les gardiens et les joueurs de champ ont des variables différentes.
    variables = [c for c in df if c.startswith("z_") and pd.notna(joueur[c])]
    if not variables or candidats[variables].isna().any().any():
        raise ValueError("Profils incomplets. Relancez le notebook 03.")
    x = candidats[variables].to_numpy(dtype=float)
    reference = joueur[variables].to_numpy(dtype=float)
    candidats["Distance"] = np.linalg.norm(x - reference, axis=1)
    candidats["Similarite"] = 100 / (1 + candidats["Distance"] / np.sqrt(len(variables)))
    candidats["Meme_cluster"] = candidats["Cluster"] == joueur["Cluster"]

    return candidats.sort_values(
        ["Meme_cluster", "Distance", "ID"], ascending=[False, True, True]
    ).head(n)
