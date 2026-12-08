import numpy as np
import pandas as pd
import streamlit as st
from sklearn.ensemble import IsolationForest
st.title("Renewable energy monitoring")
rng = np.random.default_rng(42)
n = 500
irradiance = rng.uniform(100,1000,n)
power = irradiance * 0.2 + rng.normal(0,3,n)
power[400:420] *= 0.45
df = pd.DataFrame({"irradiance":irradiance,"power":power})
df["residual"] = df.power - 0.2*df.irradiance
model = IsolationForest(random_state=42, contamination=0.03)
model.fit(df[["residual"]].iloc[:300])
df["anomaly"] = model.predict(df[["residual"]]) == -1
st.caption("Synthetic data; anomaly detection demonstration only.")
st.line_chart(df[["power"]])
st.metric("Flagged readings", int(df.anomaly.iloc[300:].sum()))
st.dataframe(df.iloc[300:][df.anomaly.iloc[300:]])
st.download_button("Export CSV",df.to_csv(index=False),"energy.csv")
