import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import streamlit as st

def generate_fake_logs():
    np.random.seed(42)

    data = {
        "time": pd.date_range("2026-04-14", periods=50, freq="min"),
        "traffic": np.random.randint(50, 500, 50),
        "attacks": np.random.choice(
            ["Normal", "Probe", "DoS", "Brute Force"],
            50,
            p=[0.5, 0.2, 0.2, 0.1]
        )
    }

    return pd.DataFrame(data)

def show_charts():

    df = generate_fake_logs()

    st.subheader("📊 Network Traffic Over Time")

    fig, ax = plt.subplots()
    ax.plot(df["time"], df["traffic"], color="blue")
    ax.set_title("Traffic Spike Simulation")
    ax.set_ylabel("Packets")
    plt.xticks(rotation=45)

    st.pyplot(fig)

    st.subheader("🔥 Attack Distribution")

    attack_counts = df["attacks"].value_counts()

    fig2, ax2 = plt.subplots()
    ax2.bar(attack_counts.index, attack_counts.values, color=["green", "orange", "red", "purple"])
    ax2.set_title("Threat Frequency")

    st.pyplot(fig2)

    st.subheader("⏱ Recent Logs")
    st.dataframe(df.tail(10))