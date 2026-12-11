from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from pathlib import Path 
import joblib

messages = [
    "I love python python and python ",
    "I'm Iranian",
    "I hate debugging",
]

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(messages)

print(vectorizer.get_feature_names_out())
print(X.toarray())