from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

texts = [
    "wifi not working",
    "internet is slow",
    "projector is broken",
    "classroom fan problem",
    "lab computer not working",
    "electricity problem",
    "college bus is late",
    "library book missing",
    "hostel water problem"
]

labels = [
    "Network",
    "Network",
    "Classroom",
    "Classroom",
    "Laboratory",
    "Electricity",
    "Transport",
    "Library",
    "Hostel"
]

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(texts)

model = LogisticRegression()
model.fit(X, labels)


def predict_category(text):
    x = vectorizer.transform([text])
    return model.predict(x)[0]