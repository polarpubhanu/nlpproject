import nltk

nltk.download('punkt')
nltk.download('punkt_tab')   
nltk.download('stopwords')

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

texts = [
    "The sun rises in the east",
    "Plants grow using sunlight through photosynthesis",
    "Big data represents highly complex and unstructured datasets",
    "Water is essential for life",
    "Machine learning helps in prediction",
    "Advanced computational systems enable complex reasoning"
]

labels = [0, 1, 2, 0, 1, 2]

stop_words = set(stopwords.words('english'))

def preprocess(text):
    words = word_tokenize(text.lower())
    words = [w for w in words if w.isalnum() and w not in stop_words]
    return " ".join(words)

processed = [preprocess(t) for t in texts]

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(processed)

model = LogisticRegression()
model.fit(X, labels)

def predict(text):
    text = preprocess(text)
    vec = vectorizer.transform([text])
    pred = model.predict(vec)[0]
    levels = ["LOW", "MEDIUM", "HIGH"]
    return levels[pred]

# Test
user_input = input("Enter text: ")
print("Result:", predict(user_input))