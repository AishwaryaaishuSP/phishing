import re
import joblib

model = joblib.load("phishing_model.pkl")

vectorizer = joblib.load("vectorizer.pkl")

keywords = [

    "verify",
    "urgent",
    "bank",
    "password",
    "click",
    "reward",
    "lottery",
    "login",
    "suspended"

]

def detect_phishing(text):

    score = 0

    found = []

    text_lower = text.lower()

    # ==============================
    # KEYWORD CHECK
    # ==============================

    for word in keywords:

        if word in text_lower:

            score += 10

            found.append(word)

    # ==============================
    # URL CHECK
    # ==============================

    urls = re.findall(r'https?://\S+', text)

    suspicious_urls = []

    for url in urls:

        if (

            "verify" in url or
            "login" in url or
            ".xyz" in url

        ):

            score += 20

            suspicious_urls.append(url)

    # ==============================
    # MACHINE LEARNING
    # ==============================

    transformed = vectorizer.transform([text])

    prediction = model.predict(transformed)[0]

    prob = model.predict_proba(transformed)

    confidence = round(max(prob[0]) * 100, 2)

    # ==============================
    # FINAL VERDICT
    # ==============================

    if score >= 60:

        verdict = "PHISHING"

    elif score >= 30:

        verdict = "SUSPICIOUS"

    else:

        if prediction == "safe":

            verdict = "SAFE"

        else:

            verdict = "SUSPICIOUS"

    return {

        "verdict": verdict,
        "score": score,
        "confidence": confidence,
        "keywords": found,
        "urls": suspicious_urls

    }