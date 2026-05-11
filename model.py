import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
import joblib

# Dataset
emails = [
    "Verify your account immediately",
    "Congratulations you won lottery",
    "Meeting tomorrow at 10am",
    "Project report attached",
    "Click here to claim reward",
    "Bank account suspended"
    "Greatnews"
]

labels = [
    "phishing",
    "phishing",
    "safe",
    "safe",
    "phishing",
    "phishing"
    "scam"
]

# Convert text to vectors
vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(emails)

# Train model
model = MultinomialNB()

model.fit(X, labels)

# Save model
joblib.dump(model, "phishing_model.pkl")
joblib.dump(vectorizer, "vectorizer.pkl")

print("Model trained successfully")