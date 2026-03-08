def check_red_flags(symptoms):

    red_flags = [
        "chest pain",
        "breathing problem",
        "difficulty breathing",
        "unconscious",
        "seizure",
        "stroke",
        "severe bleeding"
    ]

    symptoms = symptoms.lower()

    for flag in red_flags:
        if flag in symptoms:
            return True

    return False