import re

def check_url(text):

    urls = re.findall(r'(https?://\S+)', text)

    suspicious_keywords = [
        "login","verify","bank","secure",
        "update","account","wallet"
    ]

    suspicious_domains = [
        ".xyz",".top",".gq",".tk",".ml"
    ]

    risk_score = 0

    for url in urls:

        for word in suspicious_keywords:
            if word in url.lower():
                risk_score += 1

        for d in suspicious_domains:
            if d in url.lower():
                risk_score += 1

    if risk_score >= 2:
        return True
    else:
        return False