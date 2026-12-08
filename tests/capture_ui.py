"""Capture the provisioned dashboard in the disposable Docker lab."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

password = next(line.split("=",1)[1].strip() for line in Path(".env").read_text().splitlines() if line.startswith("GRAFANA_PASSWORD="))
Path("results").mkdir(exist_ok=True)
with sync_playwright() as p:
    browser = p.chromium.launch()
    context = browser.new_context(viewport={"width":1440,"height":1000})
    response = context.request.post("http://127.0.0.1:3000/login", data={"user":"admin","password":password})
    if not response.ok:
        raise RuntimeError("Grafana login failed")
    response = context.request.get("http://127.0.0.1:3000/api/search?type=dash-db")
    dashboards = response.json()
    if not dashboards:
        raise RuntimeError("No provisioned dashboards found")
    page = context.new_page()
    page.goto("http://127.0.0.1:3000"+dashboards[0]["url"]+"?from=now-15m&to=now")
    page.get_by_text(dashboards[0]["title"], exact=True).first.wait_for(timeout=60000)
    page.wait_for_timeout(12000)
    page.screenshot(path="results/grafana-ui.png", full_page=True)
    browser.close()
