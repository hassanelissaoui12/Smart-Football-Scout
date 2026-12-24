from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

MODEL = Path(__file__).resolve().parents[1] / "models" / "regression_model_v3.pkl"


@st.cache_resource
def load_model(path, modified_ns):
    return joblib.load(path)


st.html("<h1>Fiche du nouveau joueur</h1>")
estimate = "—"
position = "—"
with st.form("valuation", border=False):
    age = st.number_input("Âge (ans)", 16, 60, 22)
    left, right = st.columns(2)
    overall = left.slider("Niveau général", 1, 99, 83, format="%d/100")
    potential = right.slider("Potentiel", 1, 99, 90, format="%d/100")
    finishing = left.slider("Finition", 1, 99, 85, format="%d/100")
    defence = right.slider("Défense globale", 1, 99, 35, format="%d/100")
    speed = left.slider("Vitesse de sprint", 1, 99, 88, format="%d/100")
    dribbling = right.slider("Dribble", 1, 99, 82, format="%d/100")
    passing = left.slider("Passes courtes", 1, 99, 65, format="%d/100")
    tackle = right.slider("Tacle debout", 1, 99, 30, format="%d/100")
    stamina = left.slider("Endurance", 1, 99, 78, format="%d/100")
    submitted = st.form_submit_button("Analyser le joueur", type="primary", width="stretch")

if submitted:
    if potential < overall:
        st.error("Augmentez le potentiel ou diminuez le niveau général.")
    elif not MODEL.is_file():
        st.error("Modèle V3 introuvable. Exécutez le notebook Mahjoub_Regression_V3.ipynb.")
    else:
        profile = dict(age=age, overall=overall, potential=potential, finishing=finishing, **{"def": defence})
        # Bornes observées sur les 792 joueurs d'apprentissage de la V3.
        ranges = [(age, 18, 39), (overall, 77, 94), (potential, 77, 94),
                  (finishing, 6, 95), (defence, 17, 90)]
        if any(not low <= value <= high for value, low, high in ranges):
            st.warning("Au moins une saisie dépasse les limites des données d’apprentissage. Cette estimation est peu fiable.")
        model = load_model(MODEL, MODEL.stat().st_mtime_ns)
        inputs = pd.DataFrame([profile])[list(model.feature_names_in_)]
        value = model.predict(inputs)[0]
        estimate = f"{value / 1e6:.2f} M€".replace(".", ",")
        from player_classification import predict_position

        predicted = predict_position(age, speed, finishing, dribbling, passing, tackle, stamina)
        position = {"GK": "Gardien", "DEF": "Défenseur", "MID": "Milieu",
                    "ATT": "Attaquant", "MULTI": "Polyvalent"}[predicted]

st.html(f"""
<div class="results" aria-live="polite">
  <div class="result"><b>POSTE PRÉDIT</b><strong>{position}</strong><small>Classification</small></div>
  <div class="result"><b>VALEUR ESTIMÉE</b><strong>{estimate}</strong><small>Régression</small></div>
</div>
""")
if estimate != "—":
    st.caption(f"Profil évalué · {age} ans · Niveau {overall} · Potentiel {potential} · Finition {finishing} · Défense {defence}")

with st.expander("Comment interpréter cette estimation ?"):
    st.write("Le modèle Gradient Boosting V3 estime une valeur dans FIFA 18. Les prix de transfert actuels peuvent être très différents.")
    st.write("Profils d’apprentissage : 18 à 39 ans, niveau et potentiel de 77 à 94, finition de 6 à 95 et défense de 17 à 90.")
    st.write("Sur 198 joueurs de test, l’erreur absolue moyenne était de 733 302 €. L’erreur individuelle peut être plus élevée.")
