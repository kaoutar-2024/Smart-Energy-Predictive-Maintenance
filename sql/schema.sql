CREATE EXTENSION IF NOT EXISTS timescaledb;
CREATE TABLE IF NOT EXISTS telemetry(ts TIMESTAMPTZ NOT NULL, asset TEXT NOT NULL, power REAL, voltage REAL, current REAL);
SELECT create_hypertable('telemetry','ts',if_not_exists=>TRUE);
