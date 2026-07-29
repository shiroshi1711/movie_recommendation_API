from flask import Flask, request, jsonify
import pickle
import pandas as pd

app = Flask(__name__)

with open ("movie_model.pkl", "rb") as f:
    model = pickle.load(f)

@app.route('/')
def home():
    return "Movie genre prediction API is running..."

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    user_pref = pd.DataFrame([[
        data['action'], data['romance'], data['comedy'],
        data['scifi'], data['horror']
    ]], columns=['action', 'romance', 'comedy', 'scifi', 'horror'])

    prediction = model.predict(user_pref)
    probability = model.predict_proba(user_pref)
    confidence = probability.max()

    return jsonify({"predicted genre" : prediction[0],
                    "confidence" : confidence})

@app.route('/health')
def status():
    return jsonify({"status": "API is running!!"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)