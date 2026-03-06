def detect_scam_type(text):

    text = text.lower()

    if "bank" in text or "account" in text:
        return "Banking Phishing"

    if "job" in text or "interview" in text:
        return "Job Scam"

    if "lottery" in text or "winner" in text:
        return "Lottery Scam"

    if "crypto" in text or "bitcoin" in text:
        return "Crypto Scam"

    if "otp" in text:
        return "OTP Scam"

    return "Unknown"