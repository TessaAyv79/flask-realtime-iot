import paho.mqtt.client as mqtt
import time
import random

# MQTT ayarları
broker_address = "broker.hivemq.com"
topic = "temperature"

client = mqtt.Client()

# Retry bağlantı
def connect_with_retry():
    connected = False
    attempts = 0

    while not connected and attempts < 5:
        try:
            print(f"Connecting... Attempt {attempts + 1}")
            client.connect(broker_address, 1883)
            connected = True
            print("Connected to broker!")
        except Exception as e:
            print("Connection failed:", e)
            attempts += 1
            time.sleep(2)

    return connected

# Temperature gönderme
def publish_temperature():
    while True:
        temp = round(random.uniform(18.0, 30.0), 2)

        try:
            client.publish(topic, str(temp))
            print("Published temperature:", temp)
        except Exception as e:
            print("Publish error:", e)

        time.sleep(1)


if __name__ == "__main__":
    if connect_with_retry():
        publish_temperature()
    else:
        print("Could not connect to MQTT broker.")