HIGH_RISK_WORDS = [
    "suicide",
    "kill myself",
    "end my life",
    "die",
    "hopeless",
    "self harm"
]

def detect_risk(text):

    text = text.lower()

    for word in HIGH_RISK_WORDS:
        if word in text:
            return "HIGH"

    return "LOW"