
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import classification_report

# Load dataset
df = pd.read_csv(
    "SMSSpamCollection",
    sep="\t",
    names=["label", "message"],
)

# Convert labels into numbers
df["label"] = df["label"].map({
    "ham": 0,
    "spam": 1,
})

X = df["message"]
y = df["label"]

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y,
)

# Build the ML pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", MultinomialNB()),
])

# Train
model.fit(X_train, y_train)

# Evaluate
predictions = model.predict(X_test)

print(classification_report(
    y_test,
    predictions,
    target_names=["Ham", "Spam"],
))

# Save trained model
joblib.dump(model, "spam_detector.joblib")

print("Model saved!")
