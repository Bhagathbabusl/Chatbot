import pandas as pd
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Load dataset
df = pd.read_csv("data\chatbot_100k_dataset (1).csv")

# Features & labels
X = df["text"]
y = df["intent"]

# Vectorization
vectorizer = TfidfVectorizer(max_features=5000)
X_vec = vectorizer.fit_transform(X)

# Model
model = LogisticRegression(max_iter=200)
model.fit(X_vec, y)

# Save model
pickle.dump(model, open("model/chatbot_model.pkl", "wb"))
pickle.dump(vectorizer, open("model/vectorizer.pkl", "wb"))

print("✅ Model trained successfully!")