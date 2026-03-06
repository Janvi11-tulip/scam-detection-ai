def explain_message(text):

    suspicious_words = [
        "urgent",
        "verify",
        "bank",
        "account",
        "blocked",
        "suspended",
        "click",
        "winner",
        "prize",
        "free",
        "lottery"
    ]

    detected = []

    text = text.lower()

    for word in suspicious_words:

        if word in text:
            detected.append(word)

    return detected