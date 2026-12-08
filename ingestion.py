import json
import os
import logging
import psycopg
from live_detection import assess
import paho.mqtt.client as mqtt

logging.basicConfig(level=logging.INFO)
def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        client.subscribe("energy/telemetry", qos=1)

def on_message(client, userdata, message):
    try:
        row = json.loads(message.payload)
        values = tuple(row[k] for k in ("ts", "asset", "power", "voltage", "current"))
        expected, residual, anomaly = assess(row["asset"], row["power"], row["tick"])
        with psycopg.connect(host="db", dbname="energy", user="energy", password=os.environ["DB_PASSWORD"]) as conn:
            conn.execute("INSERT INTO telemetry(ts,asset,power,voltage,current,expected_power,residual,anomaly) VALUES (%s,%s,%s,%s,%s,%s,%s,%s)", values + (expected,residual,anomaly))
        logging.info("Stored reading for %s", row["asset"])
    except (ValueError, KeyError, psycopg.Error):
        logging.exception("Reading could not be stored")

def main():
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.on_connect = on_connect
    client.on_message = on_message
    client.connect("mqtt", 1883)
    client.loop_forever()

if __name__ == "__main__":
    main()
