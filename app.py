import streamlit as st

st.set_page_config(
    page_title="Smart Football Scout",
    page_icon="⚽",
    layout="wide"
)

st.title("⚽ Smart Football Scout")

st.write(
    "Système intelligent d'aide au recrutement "
    "de joueurs de football."
)

st.subheader("Fonctionnalités")

st.markdown("""
- Rechercher des joueurs.
- Trouver des joueurs similaires.
- Évaluer un joueur.
""")