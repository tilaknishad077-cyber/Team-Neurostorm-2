import streamlit as st
import random
import time
import pandas as pd

st.set_page_config(page_title="IoT Live Dashboard", layout="centered")

st.title("📡 Real-Time IoT Dashboard (VS Code)")

# store data
if "data" not in st.session_state:
    st.session_state.data = []

placeholder = st.empty()

while True:
    # 🔥 Simulated sensor data (replace later with real sensor)
    temp = random.randint(20, 40)

    st.session_state.data.append(temp)

    df = pd.DataFrame(st.session_state.data, columns=["Temperature"])

    with placeholder.container():
        st.subheader("🌡 Live Temperature")
        st.line_chart(df)

        st.metric(label="Current Temp", value=f"{temp} °C")

        if temp > 35:
            st.error("⚠ HIGH TEMPERATURE ALERT!")
        else:
            st.success("✔ Normal Condition")

    time.sleep(2)