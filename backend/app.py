from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import numpy as np
import os

# Import our helper modules
from weather import get_weather
from soil_mapper import get_npk_from_soil

app = Flask(__name__)
CORS(app)  # ✅ enable cross-origin requests


# Load ML model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(BASE_DIR, "..", "model", "crop_model.pkl")

with open(model_path, "rb") as file:
    model = pickle.load(file)

# -------------------------
# Routes
# -------------------------

@app.route("/")
def home():
    return "🌾 Crop Recommendation System API is running!"

# -------------------------
# Predict Crop
# -------------------------
@app.route("/predict", methods=["POST"])
def predict_crop():
    """
    Expects JSON input with either:
    1) Basic Mode:
        {
            "mode": "basic",
            "city": "Delhi",
            "soil_type": "Alluvial"
        }
    2) Advanced Mode:
        {
            "mode": "advanced",
            "city": "Delhi",
            "N": 90,
            "P": 40,
            "K": 40,
            "ph": 6.5
        }
    Returns top 3 recommended crops
    """

    data = request.get_json()

    mode = data.get("mode", "basic").lower()
    city = data.get("city")

    # -------------------------
    # Step 1: Get weather
    # -------------------------
    temperature, humidity, rainfall = get_weather(city)

    # -------------------------
    # Step 2: Get soil data
    # -------------------------
    if mode == "basic":
        soil_type = data.get("soil_type", "Alluvial")
        N, P, K, ph = get_npk_from_soil(soil_type)
    elif mode == "advanced":
        N = float(data.get("N", 90))
        P = float(data.get("P", 40))
        K = float(data.get("K", 40))
        ph = float(data.get("ph", 6.5))
    else:
        return jsonify({"error": "Invalid mode"}), 400

    # -------------------------
    # Step 3: Prepare features
    # -------------------------
    features = np.array([[N, P, K, temperature, humidity, ph, rainfall]])

    # -------------------------
    # Step 4: Predict crop probabilities
    # -------------------------
    probs = model.predict_proba(features)[0]
    classes = model.classes_

    # Top 3 crops
    top_idx = probs.argsort()[-3:][::-1]
    top_crops = [{"crop": classes[i], "probability": round(probs[i]*100, 2)} for i in top_idx]

    # -------------------------
    # Step 5: Return result
    # -------------------------
    result = {
        "mode": mode,
        "city": city,
        "weather": {
            "temperature": temperature,
            "humidity": humidity,
            "rainfall": rainfall
        },
        "top_crops": top_crops
    }

    return jsonify(result)


# -------------------------
# Run server
# -------------------------
if __name__ == "__main__":
    app.run(debug=True)
