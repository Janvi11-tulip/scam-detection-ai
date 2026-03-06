import pandas as pd
import re
import pickle

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score


# -----------------------------
# TEXT CLEANING FUNCTION
# -----------------------------

def clean_text(text):

    text = text.lower()

    # replace URLs
    text = re.sub(r'http\S+', 'url', text)

    # replace numbers
    text = re.sub(r'\d+', 'number', text)

    # remove special characters
    text = re.sub(r'[^a-z\s]', '', text)

    return text


# -----------------------------
# LOAD DATASET
# -----------------------------

data = pd.read_csv(
    "dataset/spam.csv",
    sep="\t",
    names=["label", "message"]
)

# clean messages
data["message"] = data["message"].apply(clean_text)

# convert labels
data["label"] = data["label"].map({"ham":0, "spam":1})


# -----------------------------
# SPLIT DATA
# -----------------------------

X = data["message"]
y = data["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# -----------------------------
# TF-IDF VECTORIZER
# -----------------------------

vectorizer = TfidfVectorizer(
    stop_words="english",
    ngram_range=(1,2),
    max_features=5000
)

X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)


# -----------------------------
# TRAIN MODEL
# -----------------------------

model = LogisticRegression(max_iter=200)

model.fit(X_train_vec, y_train)


# -----------------------------
# EVALUATE MODEL
# -----------------------------

y_pred = model.predict(X_test_vec)

accuracy = accuracy_score(y_test, y_pred)

print("Model Accuracy:", round(accuracy*100,2), "%")


# -----------------------------
# SAVE MODEL
# -----------------------------

pickle.dump(model, open("models/scam_model.pkl", "wb"))
pickle.dump(vectorizer, open("models/vectorizer.pkl", "wb"))

print("Model trained and saved successfully")