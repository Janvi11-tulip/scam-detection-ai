def detect_psychology(text):

    urgency = ["urgent","immediately","act now"]
    fear = ["blocked","suspended","legal action"]
    reward = ["won","prize","reward","free"]

    explanations = []

    text = text.lower()

    for word in urgency:
        if word in text:
            explanations.append("Uses urgency to pressure user")

    for word in fear:
        if word in text:
            explanations.append("Creates fear to force action")

    for word in reward:
        if word in text:
            explanations.append("Uses reward bait to attract victims")

    return explanations