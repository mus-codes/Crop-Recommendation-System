import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import pickle
import os

# Base directory (model folder)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Dataset path (absolute & safe)
data_path = os.path.join(BASE_DIR, "..", "dataset", "Crop_recommendation.csv")

# Load dataset
data = pd.read_csv(data_path)

# Features and target
X = data.drop("label", axis=1)
y = data["label"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print(f"Model Accuracy: {accuracy * 100:.2f}%")

# Save model in model folder
model_path = os.path.join(BASE_DIR, "crop_model.pkl")
with open(model_path, "wb") as file:
    pickle.dump(model, file)

print("✅ Model trained and saved as crop_model.pkl")
