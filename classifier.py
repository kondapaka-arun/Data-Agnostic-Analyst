# app/services/classifier.py
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import joblib

class TextClassifier:
    def __init__(self):
        self.vec = TfidfVectorizer(max_features=20000)
        self.clf = LogisticRegression()

    def train(self, texts, labels):
        X = self.vec.fit_transform(texts)
        self.clf.fit(X, labels)

    def predict(self, texts):
        X = self.vec.transform(texts)
        return self.clf.predict(X)

    def save(self, path):
        joblib.dump({'vec': self.vec, 'clf': self.clf}, path)

    def load(self, path):
        d = joblib.load(path)
        self.vec, self.clf = d['vec'], d['clf']
