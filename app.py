from flask import Flask, request, render_template_string, send_file
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from fpdf import FPDF

import pandas as pd
import re
import os
from datetime import datetime

# ===================================================
# FLASK APP
# ===================================================

app = Flask(__name__)

# ===================================================
# CREATE REPORTS FOLDER
# ===================================================

if not os.path.exists("reports"):

    os.makedirs("reports")

# ===================================================
# DATASET
# ===================================================

emails = [

    "Verify your account immediately",
    "Congratulations you won lottery",
    "Meeting tomorrow at 10am",
    "Project report attached",
    "Click here to claim reward",
    "Bank account suspended",
    "Happy birthday wishes",
    "Team meeting today",
    "Invoice attached successfully",
    "Lunch at 1 PM"
    "Greatnews"

]

labels = [

    "phishing",
    "phishing",
    "safe",
    "safe",
    "phishing",
    "phishing",
    "safe",
    "safe",
    "safe",
    "safe"
    "scam"

]

# ===================================================
# TRAIN MODEL
# ===================================================

vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(emails)

model = MultinomialNB()

model.fit(X, labels)

# ===================================================
# PHISHING KEYWORDS
# ===================================================

keywords = [

    "verify",
    "urgent",
    "bank",
    "password",
    "click",
    "reward",
    "lottery",
    "login",
    "suspended",
    "Greatnews"

]

# ===================================================
# DETECTION FUNCTION
# ===================================================

def detect_phishing(text):

    score = 0

    found = []

    text_lower = text.lower()

    # ===============================================
    # KEYWORD DETECTION
    # ===============================================

    for word in keywords:

        if word in text_lower:

            score += 10

            found.append(word)

    # ===============================================
    # URL DETECTION
    # ===============================================

    urls = re.findall(r'https?://\S+', text)

    suspicious_urls = []

    for url in urls:

        if (

            "verify" in url or
            "login" in url or
            ".xyz" in url

        ):

            suspicious_urls.append(url)

            score += 20

    # ===============================================
    # AI PREDICTION
    # ===============================================

    transformed = vectorizer.transform([text])

    prediction = model.predict(transformed)[0]

    probability = model.predict_proba(transformed)

    confidence = round(max(probability[0]) * 100, 2)

    # ===============================================
    # FINAL VERDICT
    # ===============================================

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

# ===================================================
# PDF REPORT GENERATOR
# ===================================================

def create_report(result):

    pdf = FPDF()

    pdf.add_page()

    pdf.set_font("Arial", "B", 18)

    pdf.cell(200, 10, "PhishGuard AI Report", ln=True)

    pdf.ln(10)

    pdf.set_font("Arial", size=13)

    pdf.cell(
        200,
        10,
        f"Date: {datetime.now()}",
        ln=True
    )

    pdf.cell(
        200,
        10,
        f"Verdict: {result['verdict']}",
        ln=True
    )

    pdf.cell(
        200,
        10,
        f"Threat Score: {result['score']}",
        ln=True
    )

    pdf.cell(
        200,
        10,
        f"Confidence: {result['confidence']}%",
        ln=True
    )

    pdf.ln(10)

    pdf.cell(200, 10,
             "Detected Keywords:",
             ln=True)

    for word in result["keywords"]:

        pdf.cell(
            200,
            10,
            f"- {word}",
            ln=True
        )

    pdf.output("reports/report.pdf")

# ===================================================
# FRONTEND HTML
# ===================================================

HTML = """

<!DOCTYPE html>

<html>

<head>

<title>PhishGuard AI</title>

<style>

body{

    background:linear-gradient(
    135deg,
    #0f172a,
    #1e293b
    );

    font-family:Arial;

    color:white;

    margin:0;

    padding:0;
}

.container{

    display:flex;

    justify-content:center;

    align-items:center;

    min-height:100vh;
}

.card{

    width:75%;

    background:#111827;

    padding:40px;

    border-radius:20px;

    box-shadow:0 0 30px rgba(0,0,0,0.5);
}

h1{

    text-align:center;

    color:#38bdf8;

    font-size:42px;
}

.subtitle{

    text-align:center;

    color:#94a3b8;

    margin-bottom:30px;
}

textarea{

    width:100%;

    padding:15px;

    border:none;

    border-radius:12px;

    background:#1e293b;

    color:white;

    font-size:16px;
}

button{

    margin-top:20px;

    background:#38bdf8;

    color:white;

    border:none;

    padding:14px 25px;

    border-radius:12px;

    font-size:18px;

    cursor:pointer;
}

button:hover{

    background:#0ea5e9;
}

.result{

    margin-top:30px;

    background:#1e293b;

    padding:25px;

    border-radius:15px;
}

.safe{

    color:#22c55e;
}

.suspicious{

    color:#facc15;
}

.phishing{

    color:#ef4444;
}

.buttons{

    margin-top:20px;

    display:flex;

    gap:20px;
}

.buttons a,
.buttons button{

    text-decoration:none;

    background:#22c55e;

    color:white;

    padding:12px 20px;

    border-radius:10px;

    border:none;
}

ul{

    padding-left:20px;
}

</style>

</head>

<body>

<div class="container">

<div class="card">

<h1>🛡️ PhishGuard AI</h1>

<p class="subtitle">

AI Powered Phishing Detection System

</p>

<form method="POST">

<textarea
name="email"
rows="12"
placeholder="Paste suspicious email here...">
</textarea>

<br>

<button type="submit">

Scan Email

</button>

</form>

{% if result %}

<div class="result">

{% if result.verdict == "SAFE" %}

<h2 class="safe">

{{ result.verdict }}

</h2>

{% elif result.verdict == "SUSPICIOUS" %}

<h2 class="suspicious">

{{ result.verdict }}

</h2>

{% else %}

<h2 class="phishing">

{{ result.verdict }}

</h2>

{% endif %}

<p>

Threat Score:
{{ result.score }}

</p>

<p>

Confidence:
{{ result.confidence }}%

</p>

<h3>Detected Keywords</h3>

<ul>

{% for word in result.keywords %}

<li>{{ word }}</li>

{% endfor %}

</ul>

<h3>Flagged URLs</h3>

<ul>

{% for url in result.urls %}

<li>{{ url }}</li>

{% endfor %}

</ul>

<div class="buttons">

<a href="/download">

Download Report

</a>

<button onclick="shareReport()">

Share Report

</button>

</div>

</div>

{% endif %}

</div>

</div>

<script>

function shareReport(){

    if(navigator.share){

        navigator.share({

            title:"PhishGuard Report",

            text:"Check this phishing detection report."

        });

    }
}

</script>

</body>

</html>

"""

# ===================================================
# HOME ROUTE
# ===================================================

@app.route("/", methods=["GET", "POST"])

def home():

    result = None

    if request.method == "POST":

        email = request.form["email"]

        result = detect_phishing(email)

        create_report(result)

    return render_template_string(

        HTML,

        result=result

    )

# ===================================================
# DOWNLOAD REPORT
# ===================================================

@app.route("/download")

def download():

    return send_file(

        "reports/report.pdf",

        as_attachment=True

    )

# ===================================================
# RUN APP
# ===================================================

if __name__ == "__main__":

    app.run(debug=True)