import pickle
from modules.psychology_detector import detect_psychology
from modules.url_detector import check_url

model = pickle.load(open("models/scam_model.pkl","rb"))
vectorizer = pickle.load(open("models/vectorizer.pkl","rb"))

msg = input("Paste message: ")

msg_vec = vectorizer.transform([msg])

prediction = model.predict(msg_vec)

prob = model.predict_proba(msg_vec)[0][1]

print("Scam probability:", round(prob*100,2),"%")

if prediction[0] == 1:
    print("⚠ Scam Message")
else:
    print("Normal Message")

tactics = detect_psychology(msg)

if tactics:
    print("Psychological tactics detected:")
    for t in tactics:
        print("-",t)

if check_url(msg):
    print("⚠ Suspicious link detected")