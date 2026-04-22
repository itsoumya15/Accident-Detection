from flask import Flask, render_template, request, redirect
import json
import random
import os

app = Flask(__name__)

# Ensure data folder exists
os.makedirs("data", exist_ok=True)


# ---------------- LOAD DATA ----------------
def load_data():
    try:
        with open("data/accident.json", "r") as f:
            return json.load(f)
    except:
        return []


# ---------------- SAVE DATA ----------------
def save_data(data):
    with open("data/accident.json", "w") as f:
        json.dump(data, f, indent=4)


# ---------------- HOME (LOGIN PAGE) ----------------
@app.route("/")
def home():
    return render_template("login.html")


# ---------------- LOGIN ----------------
@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")

    if username == "admin" and password == "1234":
        return redirect("/dashboard")
    else:
        return render_template("login.html", error="Invalid Login")


# ---------------- DASHBOARD ----------------
@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


# ---------------- PREDICT ACCIDENT ----------------
@app.route("/predict", methods=["POST"])
def predict():

    # Get form data
    name = request.form.get("name")
    accident_type = request.form.get("type")
    location = request.form.get("location")

    # Fake AI prediction
    risk = random.choice(["Low", "Medium", "High"])

    # Fake coordinates (Bangalore area)
    lat = round(random.uniform(12.8, 13.2), 6)
    lon = round(random.uniform(77.4, 77.8), 6)

    # Safety messages
    if risk == "High":
        safety = "🚨 HIGH ACCIDENT RISK DETECTED"
        advice = "Call emergency services immediately!"
    elif risk == "Medium":
        safety = "⚠️ Medium risk area"
        advice = "Drive carefully and stay alert"
    else:
        safety = "✅ Low risk area"
        advice = "Normal driving conditions"

    # Load existing data
    data = load_data()

    # Add new accident
    data.append({
        "name": name,
        "type": accident_type,
        "location": location,
        "latitude": lat,
        "longitude": lon,
        "risk": risk
    })

    # Save updated data
    save_data(data)

    # Send to frontend
    return render_template(
        "result.html",
        data={
            "name": name,
            "type": accident_type,
            "location": location,
            "latitude": lat,
            "longitude": lon,
            "risk": risk,
            "safety": safety,
            "advice": advice
        },
        accidents=data
    )


# ---------------- RUN APP ----------------
if __name__ == "__main__":
    app.run(debug=True)
