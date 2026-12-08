"""Smoke test for a disposable Compose stack."""
import subprocess
import time
import json
from urllib.request import urlopen

def compose(*args):
    return subprocess.check_output(["docker","compose",*args],text=True).strip()

def query(sql):
    return compose("exec","-T","db","psql","-U","energy","-d","energy","-Atc",sql)

def wait_for(fn, timeout=120):
    end=time.monotonic()+timeout
    while time.monotonic()<end:
        try:
            if fn(): return
        except (OSError, subprocess.CalledProcessError, ValueError):
            pass
        time.sleep(3)
    raise AssertionError("Stack did not reach expected state")

wait_for(lambda: int(query("SELECT count(DISTINCT asset) FROM telemetry"))==2)
print("Both virtual assets reached TimescaleDB")
payload=json.dumps({"ts":"2026-01-01T00:00:00Z","asset":"solar-01","tick":0,"power":30,"voltage":48,"current":0.625})
compose("exec","-T","mqtt","mosquitto_pub","-t","energy/telemetry","-q","1","-m",payload)
wait_for(lambda: int(query("SELECT count(*) FROM telemetry WHERE asset='solar-01' AND power=30 AND anomaly IS TRUE"))>=1)
print("Injected synthetic anomaly stored")
def grafana_ready():
    with urlopen("http://127.0.0.1:3000/api/health",timeout=5) as response:
        return json.load(response).get("database")=="ok"
wait_for(grafana_ready)
print("Grafana health endpoint verified")
