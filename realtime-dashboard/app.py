from flask import Flask, jsonify, render_template
from flask_socketio import SocketIO
from collections import deque
from datetime import datetime
import os
import random
import threading
import time

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY") or os.urandom(32)
socketio = SocketIO(app, cors_allowed_origins="*")

MAX_BUFFER = 10
recent_readings = deque(maxlen=20)
offline_buffer = deque(maxlen=MAX_BUFFER)

network_available = True
status = {
    "device_id": "temp-sensor-01",
    "connected": True,
    "buffered_count": 0,
    "last_retry": None,
    "last_sync": None
}
lock = threading.Lock()


def create_reading():
    return {
        "timestamp": datetime.utcnow().isoformat(timespec="seconds") + "Z",
        "temperature_c": round(random.uniform(20.0, 28.5), 1)
    }


def buffer_reading(reading):
    offline_buffer.append(reading)
    status["buffered_count"] = len(offline_buffer)


def flush_buffer():
    while offline_buffer:
        reading = offline_buffer.popleft()
        recent_readings.append(reading)
        socketio.emit("temperature_update", reading)
    status["buffered_count"] = 0
    status["last_sync"] = datetime.utcnow().isoformat(timespec="seconds") + "Z"


def sensor_loop():
    global network_available

    counter = 0
    while True:
        time.sleep(2)
        counter += 1
        reading = create_reading()

        with lock:
            # Simulate a short outage every 10th cycle.
            if counter % 10 == 0:
                network_available = False
                status["connected"] = False

            if network_available:
                recent_readings.append(reading)
                socketio.emit("temperature_update", reading)
            else:
                buffer_reading(reading)

        # Simulate retry / recovery after a brief outage.
        if not network_available:
            for _ in range(3):
                time.sleep(1)
                with lock:
                    status["last_retry"] = datetime.utcnow().isoformat(timespec="seconds") + "Z"
            with lock:
                network_available = True
                status["connected"] = True
                flush_buffer()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/status")
def api_status():
    with lock:
        return jsonify(status)


@app.route("/api/temperature/latest")
def api_latest():
    with lock:
        latest = recent_readings[-1] if recent_readings else None
        return jsonify({
            "latest": latest,
            "recent_count": len(recent_readings),
            "buffered_count": len(offline_buffer)
        })


@app.route("/api/temperature/history")
def api_history():
    with lock:
        return jsonify(list(recent_readings))


@socketio.on("connect")
def handle_connect():
    socketio.emit("status_update", status)


if __name__ == "__main__":
    thread = threading.Thread(target=sensor_loop, daemon=True)
    thread.start()
    socketio.run(app, debug=True, allow_unsafe_werkzeug=True)
