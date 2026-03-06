from flask import Flask, request, render_template
import pickle
import re
import os

from modules.psychology_detector import detect_psychology
from modules.explainer import explain_message
from modules.scam_classifier import detect_scam_type
from modules.language_detector import detect_language
from modules.scam_database import check_database
from modules.url_reputation import check_url_reputation
from modules.ocr_reader import extract_text
from modules.analytics import update_counts, generate_graph
from modules.phone_checker import validate_number, check_number, report_number, risk_level


# --------------------
# LOAD MODELS
# --------------------

sms_model = pickle.load(open("models/scam_model.pkl","rb"))
sms_vectorizer = pickle.load(open("models/vectorizer.pkl","rb"))

email_model = pickle.load(open("models/email_model.pkl","rb"))
email_vectorizer = pickle.load(open("models/email_vectorizer.pkl","rb"))

app = Flask(__name__)


# --------------------
# MAIN ROUTE
# --------------------

@app.route("/", methods=["GET","POST"])

def home():

    result = ""
    probability = ""
    tactics = []
    explanations = []
    scam_type = ""
    language = ""
    url_status = "No link detected"
    db_flag = False
    extracted_text = ""

    phone_number = ""
    report_count = 0
    risk = ""
    phone_error = ""
    report_success = False

    if request.method == "POST":

        msg = request.form.get("message","")

        # --------------------
        # IMAGE UPLOAD
        # --------------------

        if "image" in request.files:

            file = request.files["image"]

            if file.filename != "":

                os.makedirs("uploads",exist_ok=True)

                path = os.path.join("uploads",file.filename)

                file.save(path)

                extracted_text = extract_text(path)

                msg = extracted_text


        # --------------------
        # ML SCAM DETECTION
        # --------------------

        if msg:

            sms_vec = sms_vectorizer.transform([msg])
            sms_prob = sms_model.predict_proba(sms_vec)[0][1]

            email_vec = email_vectorizer.transform([msg])
            email_prob = email_model.predict_proba(email_vec)[0][1]

            base_score = (sms_prob + email_prob) / 2

            tactics = detect_psychology(msg)

            explanations = explain_message(msg)

            scam_type = detect_scam_type(msg)

            language = detect_language(msg)

            db_flag = check_database(msg)

            urls = re.findall(r'(https?://\S+)', msg)

            if len(urls) > 0:
                url_status = check_url_reputation(urls[0])

            final_score = base_score

            if len(urls) > 0:
                final_score += 0.15

            if len(tactics) > 0:
                final_score += 0.08

            if db_flag:
                final_score += 0.15

            if final_score > 1:
                final_score = 1

            probability = str(round(final_score*100,2)) + "%"

            if final_score > 0.75:
                result = "⚠ High Risk Scam"

            elif final_score > 0.50:
                result = "⚠ Possible Scam"

            else:
                result = "Normal Message"

            update_counts(result)
            generate_graph()


        # --------------------
        # PHONE NUMBER CHECK
        # --------------------

        phone_number = request.form.get("number","")

        if phone_number:

            if not validate_number(phone_number):

                phone_error = "Invalid phone number format"

            else:

                report_count = check_number(phone_number)

                risk = risk_level(report_count)


        # --------------------
        # REPORT NUMBER
        # --------------------

        report_num = request.form.get("report_number","")

        if report_num:

            if not validate_number(report_num):

                phone_error = "Invalid phone number format"

            else:

                ip = request.remote_addr

                report_success = report_number(report_num, ip)

                report_count = check_number(report_num)

                risk = risk_level(report_count)

                phone_number = report_num


    return render_template(
        "index.html",
        result=result,
        probability=probability,
        tactics=tactics,
        explanations=explanations,
        scam_type=scam_type,
        language=language,
        url_status=url_status,
        db_flag=db_flag,
        extracted_text=extracted_text,
        phone_number=phone_number,
        report_count=report_count,
        risk=risk,
        phone_error=phone_error,
        report_success=report_success
    )


if __name__ == "__main__":
    app.run(debug=True)
    import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)