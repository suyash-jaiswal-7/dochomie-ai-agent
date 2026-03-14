HIGH_RISK = [
    "chest pain",
    "difficulty breathing",
    "unconsciousness"
]

def check_risk(symptoms):

    for s in symptoms:
        if s.lower() in HIGH_RISK:
            return "HIGH"

    return "MEDIUM"