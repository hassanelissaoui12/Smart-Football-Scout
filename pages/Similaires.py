from pathlib import Path

import pandas as pd
import streamlit as st

from recommendation import preparer_joueurs, recommend_players

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/fifa_clean.csv"
PROFILES = ROOT / "models/similarite.csv"


@st.cache_data
def load_profiles(data_time, profiles_time):
    return preparer_joueurs(pd.read_csv(DATA), pd.read_csv(PROFILES))


st.html("<h1>Trouver des joueurs similaires</h1>")
try:
    players = load_profiles(DATA.stat().st_mtime_ns, PROFILES.stat().st_mtime_ns)
except (OSError, ValueError):
    st.error("Vérifiez les fichiers fifa_clean.csv et similarite.csv et leurs identifiants.")
    st.stop()

labels = {p.ID: f"{p.name} · {p.club} · {p.age} ans" for p in players.itertuples()}
left, right = st.columns([2, 1])
reference = left.selectbox("Joueur de référence", list(labels), format_func=labels.get)
budget = right.number_input("Budget du club (M€)", min_value=0.0, value=20.0, step=0.5)
player = players.loc[players.ID == reference].iloc[0]
price = f"{player.eur_value / 1e6:g} M€".replace(".", ",") if player.eur_value > 0 else "inconnue"
st.caption(f"Niveau {player.overall} · Potentiel {player.potential} · Valeur FIFA 18 : {price}")

if st.button("Trouver des alternatives", type="primary", width="stretch"):
    results = recommend_players(players, reference, budget * 1_000_000, n=5)
    if results.empty:
        st.info("Aucun profil compatible dans ce budget. Essayez un budget plus élevé.")
    else:
        st.subheader("Alternatives proposées")
        table = results[["name", "club", "age", "eur_value", "Similarite"]].copy()
        table["eur_value"] /= 1_000_000
        st.dataframe(table, hide_index=True, width="stretch", column_config={
            "name": "Joueur", "club": "Club", "age": "Âge",
            "eur_value": st.column_config.NumberColumn("Valeur", format="%.2f M€"),
            "Similarite": st.column_config.ProgressColumn(
                "Similarité", min_value=0, max_value=100, format="%.1f / 100"),
        })
st.caption("Les joueurs du même groupe statistique sont prioritaires, puis les profils les plus proches. "
           "L’indice sur 100 mesure la proximité des caractéristiques. Les gardiens sont comparés entre eux.")
