from flask import Flask, render_template, request
import pickle
from utils import get_response

app = Flask(__name__)

# Load model
model = pickle.load(open("model/chatbot_model.pkl", "rb"))
vectorizer = pickle.load(open("model/vectorizer.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chatbot():
    user_input = request.form["msg"]

    X = vectorizer.transform([user_input])
    intent = model.predict(X)[0]

    response = get_response(intent)

    return response

if __name__ == "__main__":
    app.run(debug=True)