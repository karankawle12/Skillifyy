def analyze(answers, domain):
    # Placeholder: you can later replace with real ML
    score = int((sum(answers) / len(answers)) * 100)

    if score >= 70:
        level = "Advanced"
    elif score >= 50:
        level = "Intermediate"
    else:
        level = "Beginner"

    return {
        "score": score,
        "level": level,
        "strengths": ["Basics"],
        "weaknesses": ["Advanced Topics"]
    }
