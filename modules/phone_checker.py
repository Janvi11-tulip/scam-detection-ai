import json
import os
import re

FILE = "data/spam_numbers.json"


# ------------------------
# NUMBER VALIDATION
# ------------------------

def validate_number(number):

    pattern = r"^\+?\d{10,13}$"

    return re.match(pattern, number)


# ------------------------
# LOAD DATABASE
# ------------------------

def load_db():

    if not os.path.exists(FILE):
        return {}

    with open(FILE) as f:
        return json.load(f)


# ------------------------
# SAVE DATABASE
# ------------------------

def save_db(data):

    with open(FILE,"w") as f:
        json.dump(data,f,indent=4)


# ------------------------
# CHECK NUMBER
# ------------------------

def check_number(number):

    data = load_db()

    reports = data.get(number,{}).get("reports",0)

    return reports


# ------------------------
# RISK SCORE
# ------------------------

def risk_level(reports):

    if reports == 0:
        return "Unknown"

    elif reports <= 3:
        return "Low Risk"

    elif reports <= 10:
        return "Possible Spam"

    else:
        return "High Risk Spam"


# ------------------------
# REPORT NUMBER
# ------------------------

def report_number(number, ip):

    data = load_db()

    if number not in data:

        data[number] = {
            "reports": 0,
            "ips": []
        }

    # anti fake reporting
    if ip in data[number]["ips"]:
        return False

    data[number]["reports"] += 1
    data[number]["ips"].append(ip)

    save_db(data)

    return True