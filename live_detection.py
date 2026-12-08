"""Baseline residual detector for the synthetic telemetry laboratory."""
import math

def assess(asset, power, tick):
    if asset == "solar-01":
        expected = 150 + 60 * math.sin(tick / 30)
    elif asset == "wind-01":
        expected = 100 + 40 * math.sin(tick / 17)
    else:
        raise ValueError("Unknown simulated asset")
    residual = power - expected
    return expected, residual, abs(residual) > 12
