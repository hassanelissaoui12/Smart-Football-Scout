position_groups = {
    "GK": ["gk"],

    "DEF": ["cb", "lb", "rb", "lcb", "rcb",
            "lwb", "rwb"],

    "MID": ["cm", "cam", "cdm", "lm", "rm",
            "lcm", "rcm", "lam", "ram",
            "ldm", "rdm"],

    "ATT": ["st", "cf", "lw", "rw",
            "ls", "rs", "lf", "rf"]
}

def search_players(
    df,
    name=None,
    min_age=None,
    max_age=None,
    position=None,
    nationality=None,
    min_overall=None,
    max_budget=None,
    club=None,
    league=None,
    min_potential=None
):
    results = df.copy()

    if name:
        results = results[
            results["name"].str.contains(
                name, case=False, na=False, regex=False
            )
        ]

    if min_age is not None:
        results = results[results["age"] >= min_age]

    if max_age is not None:
        results = results[results["age"] <= max_age]

    if position:
        if position in position_groups:
            columns = [
                "prefers_" + p
                for p in position_groups[position]
            ]
            results = results[
                results[columns].any(axis=1)
                ]
        else:
            results = results[
                results["position_category"] == position
            ]

    if nationality:
        results = results[
            results["nationality"] == nationality
        ]

    if min_overall is not None:
        results = results[
            results["overall"] >= min_overall
        ]

    if max_budget is not None:
        results = results[
            results["eur_value"] <= max_budget
        ]

    if club:
        results = results[results["club"] == club]

    if league:
        results = results[results["league"] == league]

    if min_potential is not None:
        results = results[
            results["potential"] >= min_potential
        ]
        

    return results.sort_values(
        by="overall", ascending=False
    )