import requests

API_KEY = "2c3355b1a23a08dc38a5df90a924e57217ef7b2985f57d7d80a20a7dd32d5ddc"

def check_url_reputation(url):

    api = "https://www.virustotal.com/api/v3/urls"

    headers = {
        "x-apikey": API_KEY
    }

    data = {"url": url}

    r = requests.post(api, headers=headers, data=data)

    if r.status_code == 200:
        return "Checked"
    else:
        return "Unknown"