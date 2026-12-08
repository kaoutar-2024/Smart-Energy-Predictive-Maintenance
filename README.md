# Smart Energy and Predictive Maintenance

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

The current version is a solar-output anomaly demonstration, not a validated failure predictor. MQTT ingestion, TimescaleDB persistence and Grafana integration are not connected yet. Evaluation on independent real-world data and wind telemetry are future work. No performance metrics are claimed.

## Automated checks

Run `python -m unittest discover -s tests -v` from the repository root after installing dependencies. The test suite is provided but has not yet been verified in the target environment.
