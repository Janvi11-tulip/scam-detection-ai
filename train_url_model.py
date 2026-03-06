import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score


# ---------------------------
# LOAD DATASET
# ---------------------------

data = pd.read_csv(
    "dataset/phishing_urls.csv",
    encoding="latin-1",
    on_bad_lines="skip",
    low_memory=False
)

print("Columns:", data.columns)


# ---------------------------
# REMOVE DOMAIN COLUMN
# ---------------------------

if "domain" in data.columns:
    data = data.drop(columns=["domain"])


# ---------------------------
# CONVERT ALL COLUMNS TO NUMERIC
# ---------------------------

data = data.apply(pd.to_numeric, errors="coerce")


# ---------------------------
# REMOVE INVALID ROWS
# ---------------------------

data = data.dropna()


# ---------------------------
# REDUCE SIZE (RAM SAFE)
# ---------------------------

data = data.sample(20000, random_state=42)


# ---------------------------
# FEATURES AND LABEL
# ---------------------------

X = data.drop("label", axis=1)
y = data["label"]


# ---------------------------
# SPLIT DATA
# ---------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# ---------------------------
# TRAIN MODEL
# ---------------------------

model = LogisticRegression(max_iter=200)

model.fit(X_train, y_train)


# ---------------------------
# EVALUATE
# ---------------------------

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("URL Model Accuracy:", round(accuracy*100,2), "%")


# ---------------------------
# SAVE MODEL
# ---------------------------

pickle.dump(model, open("models/url_model.pkl", "wb"))

print("URL model saved successfully")