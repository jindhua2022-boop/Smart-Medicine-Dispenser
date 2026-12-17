from flask import Flask, render_template, request, jsonify
import pyrebase
import os
from dotenv import load_dotenv

load_dotenv()  # Load stuff from .env

app = Flask(__name__)

firebaseConfig = {
    "apiKey": os.getenv("FIREBASE_API_KEY"),
    "authDomain": os.getenv("FIREBASE_AUTH_DOMAIN"),
    "databaseURL": os.getenv("FIREBASE_DATABASE_URL"),
    "projectId": os.getenv("FIREBASE_PROJECT_ID"),
    "storageBucket": os.getenv("FIREBASE_STORAGE_BUCKET"),
    "messagingSenderId": os.getenv("FIREBASE_MESSAGING_SENDER_ID"),
    "appId": os.getenv("FIREBASE_APP_ID"),
    "measurementId": os.getenv("FIREBASE_MEASUREMENT_ID")
}

firebase = pyrebase.initialize_app(firebaseConfig)
db = firebase.database()

@app.route("/")
def index():
    data = db.child("pill_dispenser").get().val() or {"dispense_status": {}, "alerts": {"missed_doses": []}}
    return render_template("index.html", data=data)

@app.route("/set_schedule", methods=["POST"])
def set_schedule():
    new_schedule = request.json
    formatted_schedule = {}

    for key, time_str in new_schedule.items():
        if time_str:
            formatted_schedule[key] = {
                "time": time_str,
                "dispensed": False,
                "taken": False
            }

    db.child("pill_dispenser").child("dispense_status").set(formatted_schedule)
    return jsonify({"success": True, "message": "Schedule updated successfully"}), 200

@app.route("/get_schedule")
def get_schedule():
    data = db.child("pill_dispenser").get().val() or {"dispense_status": {}, "alerts": {"missed_doses": []}}
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=int(os.environ.get('PORT', 8080)))
