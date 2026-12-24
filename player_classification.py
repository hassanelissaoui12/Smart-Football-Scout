import joblib
import pandas as pd
from pathlib import Path

model_path = (
    Path(__file__).resolve().parent
    / "models"
    / "position_classifier.joblib"
)

try:
    model = joblib.load(model_path)
except TypeError as exc:
    # Older sklearn trees cannot be deserialized with sklearn 1.10.
    if "__cinit__() takes exactly 4 positional arguments" not in str(exc):
        raise
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.model_selection import train_test_split

    # Reproduce the winning model from notebooks/classification.ipynb once per process.
    data = pd.read_csv(model_path.parents[1] / "data" / "fifa_clean.csv")
    features = ["age", "sprint_speed", "finishing", "dribbling",
                "short_passing", "standing_tackle", "stamina"]
    train, _ = train_test_split(data, train_size=0.7, random_state=0,
                                stratify=data["position_category"])
    model = RandomForestClassifier(max_features=3, n_estimators=300, random_state=0)
    model.fit(train[features], train["position_category"])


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
