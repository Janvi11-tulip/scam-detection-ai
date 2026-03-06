import json

def check_database(value):

    with open("data/scam_database.json") as f:
        db = json.load(f)

    if value in db["numbers"]:
        return True

    if value in db["links"]:
        return True

    if value in db["emails"]:
        return True

    return False