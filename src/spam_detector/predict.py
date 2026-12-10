
import joblib

model = joblib.load("spam_detector.joblib")

while True:
    message = input("\nEnter a message (or 'exit'): ")

    if message.lower() == "exit":
        break

    prediction = model.predict([message])[0]
    probability = model.predict_proba([message])[0]

    label = "SPAM" if prediction == 1 else "HAM"

    print(f"Prediction: {label}")
    print(f"Spam probability: {probability[1]:.2%}")
