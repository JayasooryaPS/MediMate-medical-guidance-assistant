TRUSTED_ADVICE = {
    "headache": "Rest, hydrate, and monitor symptoms. Seek medical attention if severe or persistent.",
    "fever": "Keep hydrated, monitor temperature, and consult a doctor if high or prolonged.",
    "cough": "Hydrate and consider warm fluids. Visit a healthcare provider if persistent or severe."
}

def validate_advice(symptoms, ai_response):
    """
    Checks AI response against trusted advice for known symptoms.
    Returns validated or modified response.
    """
    validated_parts = []
    for s in symptoms:
        if s in TRUSTED_ADVICE:
            validated_parts.append(TRUSTED_ADVICE[s])
    if validated_parts:
        return " ".join(validated_parts)
    return ai_response
