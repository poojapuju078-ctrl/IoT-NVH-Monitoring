import streamlit as st
import pandas as pd

st.set_page_config(page_title="NVH Monitoring", layout="wide")

st.title("🏭 IoT Machinery NVH Monitoring System")

df = pd.read_csv("nvh_data.csv")

latest = df.iloc[-1]

col1, col2, col3 = st.columns(3)

col1.metric("Current Vibration", latest["Vibration"])
col2.metric("Current Noise", latest["Noise"])
col3.metric("Machine Status", latest["Status"])

st.subheader("Vibration Trend")
st.line_chart(df["Vibration"])

st.subheader("Noise Trend")
st.line_chart(df["Noise"])

st.subheader("Sensor Data")
st.dataframe(df.tail(20))