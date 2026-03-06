import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score


# ------------------------
# LOAD DATASET
# ------------------------

data = pd.read_csv("dataset/phishing_emails.csv")

print("Columns:", data.columns)


# ------------------------
# SELECT COLUMNS
# ------------------------

X = data["Email Text"]
y = data["Email Type"]


# ------------------------
# CLEAN DATA
# ------------------------

# remove empty rows
data = data.dropna(subset=["Email Text","Email Type"])

X = data["Email Text"].astype(str)
y = data["Email Type"].astype(str)


# ------------------------
# FIX LABEL VALUES
# ------------------------

y = y.str.lower()

y = y.replace({
    "phishing email":1,
    "phishing":1,
    "spam":1,

    "safe email":0,
    "safe":0,
    "legitimate":0
})


# ------------------------
# VECTORIZE TEXT
# ------------------------

vectorizer = TfidfVectorizer(
    stop_words="english",
    ngram_range=(1,2),
    max_features=5000
)

X_vec = vectorizer.fit_transform(X)


# ------------------------
# TRAIN TEST SPLIT
# ------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X_vec,
    y,
    test_size=0.2,
    random_state=42
)


# ------------------------
# TRAIN MODEL
# ------------------------

model = LogisticRegression(max_iter=200)

model.fit(X_train, y_train)


# ------------------------
# EVALUATE MODEL
# ------------------------

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("Email Model Accuracy:", round(accuracy*100,2), "%")


# ------------------------
# SAVE MODEL
# ------------------------

# save model
pickle.dump(model, open("models/email_model.pkl","wb"))

# save vectorizer
pickle.dump(vectorizer, open("models/email_vectorizer.pkl","wb"))

print("Email model saved successfully")