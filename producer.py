import json
import math
import random
import time
from datetime import datetime, timezone
import paho.mqtt.client as mqtt

def main():
    rng = random.Random(42)
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.connect("mqtt", 1883)
    client.loop_start()
    tick = 0
    try:
        while True:
            for asset in ("solar-01", "wind-01"):
                baseline = 150 + 60 * math.sin(tick / 30) if asset.startswith("solar") else 100 + 40 * math.sin(tick / 17)
                fault = tick % 120 >= 105
                power = max(0, baseline * (0.45 if fault else 1) + rng.gauss(0, 3))
                voltage = 48.0
                payload = dict(ts=datetime.now(timezone.utc).isoformat(), asset=asset, tick=tick, power=power, voltage=voltage, current=power/voltage)
                client.publish("energy/telemetry", json.dumps(payload), qos=1).wait_for_publish(timeout=5)
            tick += 1
            time.sleep(2)
    finally:
        client.disconnect()
        client.loop_stop()

if __name__ == "__main__":
    main()
