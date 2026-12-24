import joblib
import pandas as pd
from pathlib import Path

model_path = (
    Path(__file__).resolve().parent
    / "models"
    / "position_classifier.joblib"
)

model = joblib.load(model_path)


def predict_position(
    age,
    sprint_speed,
    finishing,
    dribbling,
    short_passing,
    standing_tackle,
    stamina
):
    player = pd.DataFrame([{
        "age": age,
        "sprint_speed": sprint_speed,
        "finishing": finishing,
        "dribbling": dribbling,
        "short_passing": short_passing,
        "standing_tackle": standing_tackle,
        "stamina": stamina
    }])

    prediction = model.predict(player)

    return prediction[0]