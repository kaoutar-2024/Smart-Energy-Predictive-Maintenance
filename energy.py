import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest

def simulate(seed=42):
    rng = np.random.default_rng(seed)
    irradiance = rng.uniform(100, 1000, 500)
    power = irradiance * 0.2 + rng.normal(0, 3, 500)
    power[400:420] *= 0.45
    frame = pd.DataFrame({"irradiance": irradiance, "power": power})
    frame["residual"] = frame.power - 0.2 * frame.irradiance
    frame["injected_fault"] = False
    frame.loc[400:419, "injected_fault"] = True
    return frame

def detect(frame):
    model = IsolationForest(random_state=42, contamination=0.03)
    model.fit(frame[["residual"]].iloc[:300])
    return model.predict(frame[["residual"]]) == -1
