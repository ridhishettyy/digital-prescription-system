# Drug interaction dictionary
INTERACTIONS = {
    ("clarithromycin", "simvastatin"): "HIGH",
    ("warfarin", "aspirin"): "HIGH",
    ("ibuprofen", "prednisone"): "MEDIUM",
    ("sertraline", "alprazolam"): "MEDIUM",
    ("omeprazole", "clopidogrel"): "MEDIUM",
}

def check_interactions(medicines):
    warnings = []

    # normalize (VERY IMPORTANT)
    meds = [m.strip().lower() for m in medicines]

    for i in range(len(meds)):
        for j in range(i + 1, len(meds)):
            pair = (meds[i], meds[j])
            reverse_pair = (meds[j], meds[i])

            if pair in INTERACTIONS:
                warnings.append({
                    "pair": f"{meds[i]} + {meds[j]}",
                    "level": INTERACTIONS[pair]
                })

            elif reverse_pair in INTERACTIONS:
                warnings.append({
                    "pair": f"{meds[j]} + {meds[i]}",
                    "level": INTERACTIONS[reverse_pair]
                })

    return warnings