import json
import os
import time
from datetime import datetime, timezone
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
DATA_FILE = os.path.join(os.path.dirname(__file__), "training_data.json")


def load_data():
    if not os.path.exists(DATA_FILE):
        return {"sessions": [], "active_session": None}
    with open(DATA_FILE) as f:
        return json.load(f)


def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)


def get_totals(sessions):
    total_seconds = sum(s["duration"] for s in sessions)
    total_minutes = total_seconds / 60
    total_hours = total_seconds / 3600
    days_trained = len(set(s["date"] for s in sessions))
    return {
        "total_seconds": int(total_seconds),
        "total_minutes": int(total_minutes),
        "total_hours": round(total_hours, 2),
        "days_trained": days_trained,
    }


def get_daily_history(sessions):
    daily = {}
    for s in sessions:
        date = s["date"]
        daily[date] = daily.get(date, 0) + s["duration"]
    result = []
    for date_str, secs in sorted(daily.items(), reverse=True):
        dt = datetime.strptime(date_str, "%Y-%m-%d")
        result.append({
            "date": date_str,
            "day_name": dt.strftime("%A"),
            "formatted": dt.strftime("%b %d, %Y"),
            "seconds": int(secs),
            "hours": round(secs / 3600, 2),
            "minutes": int(secs / 60),
        })
    return result


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/status")
def status():
    data = load_data()
    active = data.get("active_session")
    elapsed = 0
    if active:
        elapsed = int(time.time() - active["start"])
    totals = get_totals(data["sessions"])
    return jsonify({
        "active": active is not None,
        "elapsed": elapsed,
        **totals,
    })


@app.route("/api/start", methods=["POST"])
def start():
    data = load_data()
    if data.get("active_session"):
        return jsonify({"error": "Session already active"}), 400
    data["active_session"] = {"start": time.time()}
    save_data(data)
    return jsonify({"ok": True})


@app.route("/api/stop", methods=["POST"])
def stop():
    data = load_data()
    active = data.get("active_session")
    if not active:
        return jsonify({"error": "No active session"}), 400
    duration = time.time() - active["start"]
    date_str = datetime.now().strftime("%Y-%m-%d")
    data["sessions"].append({
        "date": date_str,
        "start": active["start"],
        "end": time.time(),
        "duration": duration,
    })
    data["active_session"] = None
    save_data(data)
    totals = get_totals(data["sessions"])
    return jsonify({"ok": True, "duration": duration, **totals})


@app.route("/api/history")
def history():
    data = load_data()
    return jsonify(get_daily_history(data["sessions"]))


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
