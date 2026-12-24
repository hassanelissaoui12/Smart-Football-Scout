import streamlit as st
import pandas as pd

from pathlib import Path
from player_search import search_players

st.html("<h1>Rechercher un joueur</h1>")

# Chargement du dataset
data_path = (
    Path(__file__).resolve().parent.parent
    / "data" / "fifa_clean.csv"
)

df = pd.read_csv(data_path)

# Catégories des postes
positions = {
    "Tous": None,
    "Gardien": "GK",
    "Défenseur": "DEF",
    "Milieu": "MID",
    "Attaquant": "ATT",
    "Polyvalent": "MULTI"
}

# Formulaire de recherche
with st.form("search_form", border=False):

    st.subheader("Critères de recrutement")

    position = st.selectbox(
        "Poste recherché",
        list(positions.keys())
    )

    col1, col2 = st.columns(2)

    with col1:
        min_age, max_age = st.slider(
            "Tranche d'âge", 18, 39, (18, 39)
        )

        min_overall = st.slider(
            "Niveau général minimum", 0, 100, 77
        )

    with col2:
        max_budget = st.number_input(
            "Budget maximum (M€)",
            min_value=0.0,
            value=20.0,
            step=0.5,
            format="%.1f"
        )

        min_potential = st.slider(
            "Potentiel minimum", 0, 100, 77
        )

    submitted = st.form_submit_button("Rechercher", type="primary", width="stretch")

# Exécution de la recherche
if submitted:

    results = search_players(
        df.loc[df.eur_value > 0],
        position=positions[position],
        min_age=min_age,
        max_age=max_age,
        min_overall=min_overall,
        max_budget=max_budget * 1_000_000,
        min_potential=min_potential
    )

    results = results.sort_values(["potential", "overall"], ascending=False)
    st.subheader(f"{len(results)} joueurs trouvés" if len(results) != 1 else "1 joueur trouvé")

    if results.empty:
        st.warning("Aucun joueur ne correspond aux critères.")

    else:
        results["eur_value"] /= 1_000_000
        results["position_category"] = results["position_category"].map(
            {code: label for label, code in positions.items()})
        st.dataframe(
            results[[
                "name",
                "age",
                "club",
                "nationality",
                "position_category",
                "overall",
                "potential",
                "eur_value"
            ]],
            hide_index=True,
            column_config={
                "name": "Joueur", "age": "Âge", "club": "Club", "nationality": "Nationalité",
                "position_category": "Poste", "overall": "Niveau", "potential": "Potentiel",
                "eur_value": st.column_config.NumberColumn("Valeur", format="%.2f M€"),
            }
        )

st.caption("Tri par potentiel décroissant. Les joueurs sans valeur connue sont exclus.")
