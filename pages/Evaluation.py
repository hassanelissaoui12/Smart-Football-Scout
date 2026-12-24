import streamlit as st

from player_classification import predict_position


st.title("Évaluer un nouveau joueur")

with st.form("evaluation_form"):

    age = st.number_input("Âge (ans)", 18, 39, 19)

    left, right = st.columns(2)

    sprint_speed = left.slider("Vitesse", 1, 99, 88)
    finishing = right.slider("Finition", 1, 99, 85)

    dribbling = left.slider("Dribble", 1, 99, 82)
    short_passing = right.slider("Passes courtes", 1, 99, 65)

    standing_tackle = left.slider("Défense (tacle debout)", 1, 99, 30)
    stamina = right.slider("Endurance", 1, 99, 78)

    submitted = st.form_submit_button("Analyser le joueur")

if submitted:

    position = predict_position(
        age=age,
        sprint_speed=sprint_speed,
        finishing=finishing,
        dribbling=dribbling,
        short_passing=short_passing,
        standing_tackle=standing_tackle,
        stamina=stamina
    )

    positions = {
        "GK": "Gardien",
        "DEF": "Défenseur",
        "MID": "Milieu",
        "ATT": "Attaquant",
        "MULTI": "Polyvalent"
    }

    st.metric("Poste prédit", positions[position])
