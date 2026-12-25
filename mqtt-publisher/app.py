from flask import Flask, jsonify, render_template
import paho.mqtt.client as mqtt
import threading
import time
import random

app = Flask(__name__)

broker_address = "broker.hivemq.com"
topic = "temperature"
client = mqtt.Client()

retry_count = 5
retry_delay = 2

publishing = False
latest_temperature = None


def connect_with_retry():
    attempts = 0
    while attempts < retry_count:
        try:
            print(f"Connecting... Attempt {attempts + 1}")
            client.connect(broker_address, 1883)
            print("Connected to broker!")
            return True
        except Exception as e:
            print("Connection failed:", e)
            attempts += 1
            time.sleep(retry_delay)

    print("Failed to connect after retries.")
    return False


def publish_temperature():
    global publishing, latest_temperature

    while publishing:
        temp = round(random.uniform(18.0, 30.0), 2)
        latest_temperature = temp

        try:
            client.publish(topic, str(temp))
            print("Published temperature:", temp)
        except Exception as e:
            print("Publish error:", e)

        time.sleep(1)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/publish", methods=["GET"])
def start_publishing():
    global publishing

    if not publishing:
        publishing = True
        thread = threading.Thread(target=publish_temperature)
        thread.daemon = True
        thread.start()
        return jsonify({"message": "Temperature publishing started."})
    else:
        return jsonify({"message": "Temperature publishing already in progress."})


@app.route("/temperature", methods=["GET"])
def get_temperature():
    return jsonify({"temperature": latest_temperature})


if __name__ == "__main__":
    if connect_with_retry():
        app.run(debug=True)
    else:
        print("Could not connect to MQTT broker. Flask app not started.")