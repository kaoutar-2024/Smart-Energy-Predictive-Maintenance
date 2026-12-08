<h1 align="center">Smart Energy & Predictive Maintenance</h1>
<p align="center"><strong>Renewable energy telemetry and anomaly detection lab</strong></p>
<p align="center">Python · MQTT · TimescaleDB · Grafana · Docker</p>
<p align="center"><a href="https://github.com/kaoutar-2024/Smart-Energy-Predictive-Maintenance/actions/runs/48156541301"><img alt="Verified workflow" src="https://img.shields.io/badge/verified%20workflow-passed-brightgreen"></a> <a href="https://github.com/kaoutar-2024/Smart-Energy-Predictive-Maintenance/actions"><img alt="CI" src="https://github.com/kaoutar-2024/Smart-Energy-Predictive-Maintenance/actions/workflows/checks.yml/badge.svg"></a> <img alt="Scope" src="https://img.shields.io/badge/scope-software%20prototype-blue"></p>

## Highlights

- Synthetic solar and wind telemetry
- Offline Isolation Forest experiment
- Live residual-based anomaly detection
- Docker integration test and Grafana health check

## Visual overview

![Architecture](docs/architecture.svg)

![Illustrative animation](docs/demo-cycle.svg)

[Verified test results](https://github.com/kaoutar-2024/Smart-Energy-Predictive-Maintenance/actions/runs/48156541301) · [Demo export workflow](https://github.com/kaoutar-2024/Smart-Energy-Predictive-Maintenance/actions/runs/48157190222) · [Validation scope and limitations](docs/validation.md)

The demo export workflow passed and its artifact is available: **[Download demonstration archive (GIF / MP4)](https://github.com/kaoutar-2024/Smart-Energy-Predictive-Maintenance/actions/runs/48157190222/artifacts/16214531728)**. GitHub sign-in may be required. This archive expires on March 8, 2027; rerun the workflow to regenerate it. These are generated simulations, not recordings of a physical installation.

## Generated demonstration

![Synthetic solar anomaly detection](docs/media/demo.gif)

[View MP4 demonstration](docs/media/demo.mp4)

Generated from synthetic solar inputs evaluated by the live residual detector. This is not a Grafana screen recording or evidence of real equipment failure prediction.

## Project details

A renewable-energy monitoring prototype focused on identifying abnormal power output relative to irradiance. Synthetic readings make it possible to experiment without access to an energy installation.

## Current pipeline
```mermaid
flowchart LR
 S[Synthetic readings] --> R[Power residual]
 R --> M[Isolation Forest]
 M --> D[Streamlit dashboard]
 D --> E[CSV export]
```

The generator introduces a power reduction into a later segment of the series. The model is fitted on the first 300 readings and flags unusual residuals in the remaining segment. A fixed random seed makes the demonstration reproducible.

## Installation
```bash
python -m venv .venv
pip install -r requirements.txt
streamlit run app.py
```
Activate the environment before installing dependencies.

The dashboard displays power, flagged readings and a CSV export.

## Repository layout

- `app.py`: simulation, feature engineering, anomaly model and dashboard.
- `sql/schema.sql`: proposed TimescaleDB storage schema.
- `requirements.txt`: Python dependencies.

## Limitations and next steps

The current version is a solar-output anomaly demonstration, not a validated failure predictor. A separate live telemetry stack is provided below; its integration smoke test passed. The live stream uses a separate deterministic residual detector; the offline Isolation Forest remains a separate experiment. Evaluation on independent real-world data remains future work; the live simulator includes synthetic wind telemetry. No performance metrics are claimed.

## Automated checks

Run `python -m unittest discover -s tests -v` from the repository root after installing dependencies. The unit tests passed in GitHub Actions.

## Live telemetry stack

```mermaid
flowchart LR
 P[Solar and wind simulator] -->|MQTT QoS 1| M[Mosquitto]
 M --> I[Python ingestion]
 I --> T[(TimescaleDB)]
 T --> G[Grafana]
```

With Docker Desktop running, copy `.env.example` to `.env` and replace both example passwords. From the repository root:

```powershell
Copy-Item .env.example .env
# Edit .env before starting
docker compose up -d --build
docker compose ps
docker compose logs -f ingestion
```

Open http://localhost:3000 and sign in as admin using GRAFANA_PASSWORD. Select the Renewable Energy Lab dashboard. The simulator publishes two synthetic assets every two seconds.

Verify database ingestion:

```bash
docker compose exec db psql -U energy -d energy -c "SELECT asset, count(*) FROM telemetry GROUP BY asset;"
docker compose down
```

The database and dashboard volumes persist after shutdown. The MQTT broker is anonymous and intended only for this local lab. Database writes currently use one connection per message; duplicate delivery and database outages are not handled reliably. Grafana uses the lab database account; a production deployment would require a read-only role, authentication and encrypted transport. The live stack passed its automated ingestion and Grafana health smoke test.

## Visual architecture

![Energy telemetry architecture](docs/architecture.svg)

## Live anomaly detection

The simulator sends its tick index with each measurement. The ingestion service compares measured power with the known synthetic baseline and flags absolute residuals above 12 W. This is a deterministic lab detector, not a trained predictive maintenance model. Grafana includes a binary anomaly timeline.

For an existing database volume, apply the migration before rebuilding:

```bash
docker compose exec -T db psql -U energy -d energy -f /docker-entrypoint-initdb.d/02-alerts.sql
docker compose up -d --build
```

If the migration file is not mounted yet, run docker compose up -d db first. New volumes apply it automatically. Run python -m unittest discover -s tests -v for the local tests. The automated ingestion smoke test passed.

## Automated checks

[View GitHub Actions runs](https://github.com/kaoutar-2024/Smart-Energy-Predictive-Maintenance/actions). The workflow performs selected prototype checks; a successful run does not establish full runtime integration or hardware validation.

## Animated concept demonstration

![Concept demonstration](docs/demo-cycle.svg)

This animation explains the intended workflow; it is not a runtime recording. Some viewers may display a static frame.

## Live Grafana dashboard

![Grafana dashboard captured from the running Docker lab](docs/media/grafana-ui.png)

Browser capture from the running synthetic telemetry stack. [Integration and capture run](https://github.com/kaoutar-2024/Smart-Energy-Predictive-Maintenance/actions/runs/48158789081).
