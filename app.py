import streamlit as st
from sklearn.metrics import precision_score, recall_score
from energy import simulate, detect

st.set_page_config(page_title="Energy monitoring", layout="wide")
st.title("Renewable energy monitoring")
st.caption("Synthetic solar telemetry — anomaly detection demonstration.")
df = simulate()
df["anomaly"] = detect(df)
test = df.iloc[300:]
a,b,c = st.columns(3)
a.metric("Flagged readings", int(test.anomaly.sum()))
b.metric("Precision", f"{precision_score(test.injected_fault,test.anomaly,zero_division=0):.2f}")
c.metric("Recall", f"{recall_score(test.injected_fault,test.anomaly,zero_division=0):.2f}")
st.line_chart(df[["power"]])
st.subheader("Flagged readings")
st.dataframe(test[test.anomaly])
st.download_button("Export CSV",df.to_csv(index=False),"energy.csv")
