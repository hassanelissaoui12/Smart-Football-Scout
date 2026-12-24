import streamlit as st
import pandas as pd

from pathlib import Path
from player_search import search_players

st.title("🔎 Rechercher un joueur")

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
    "Attaquant": "ATT"
}

# Formulaire de recherche
with st.form("search_form"):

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
            "Overall minimum", 0, 100, 77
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

    submitted = st.form_submit_button("Rechercher")

# Exécution de la recherche
if submitted:

    results = search_players(
        df,
        position=positions[position],
        min_age=min_age,
        max_age=max_age,
        min_overall=min_overall,
        max_budget=max_budget * 1_000_000,
        min_potential=min_potential
    )

    st.subheader(f"{len(results)} joueurs trouvés")

    if results.empty:
        st.warning("Aucun joueur ne correspond aux critères.")

    else:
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
            hide_index=True
        )