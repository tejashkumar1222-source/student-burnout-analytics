from flask import Flask, request, jsonify
import joblib
import numpy as np

app = Flask(__name__)

model = joblib.load("models/burnout_model.pkl")
scaler = joblib.load("models/scaler.pkl")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        features = request.json["features"]

        # 🔴 IMPORTANT: model expects FIRST 5 features ONLY
        features = features[:5]

        features = np.array(features).reshape(1, -1)
        features = scaler.transform(features)

        pred = model.predict(features)[0]
        risk = ["Low", "Medium", "High"][pred]

        return jsonify({"Burnout Risk": risk})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

app.run(debug=True)