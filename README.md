# Real-Time IoT with Flask

**Two small apps that move simulated sensor data with MQTT and WebSockets.**

> Coursework for CST8916 Remote Data and Real-Time Applications, Algonquin College, 2026.

| Folder | What it does |
|---|---|
| `mqtt-publisher/` | Publishes temperatures to an MQTT broker, with connection retries and a separate subscriber |
| `realtime-dashboard/` | Live dashboard over WebSockets that buffers readings during an outage and syncs them afterwards |

## Getting started

```bash
git clone https://github.com/TessaAyv79/flask-realtime-iot.git
cd flask-realtime-iot
pip install flask flask-socketio "paho-mqtt<2"
cd realtime-dashboard && python app.py
```

## Limitations

Sensor data and network outages are simulated. The MQTT app uses a public test broker without
encryption, so do not send real data through it.

## Author

**Tessa Nejla Ayvazoglu** · Waterloo, ON
[LinkedIn](https://linkedin.com/in/tessa-nejla-ayvazoglu) · [GitHub](https://github.com/TessaAyv79)
