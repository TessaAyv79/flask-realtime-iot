import paho.mqtt.client as mqtt

# MQTT ayarları
broker_address = "broker.hivemq.com"
topic = "temperature"

# Bağlantı olunca çalışır
def on_connect(client, userdata, flags, rc):
    print("Connected with result code " + str(rc))
    client.subscribe(topic)

# Mesaj gelince çalışır
def on_message(client, userdata, msg):
    print("Received temperature:", msg.payload.decode())

# Client oluştur
client = mqtt.Client()

client.on_connect = on_connect
client.on_message = on_message

# Broker'a bağlan
client.connect(broker_address, 1883)

# Sürekli dinle
client.loop_forever()