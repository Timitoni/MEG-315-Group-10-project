import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import io

st.set_page_config(layout="wide")

st.title("AD-HTC Fuel-Enhanced Gas + HTC Steam Cycle Simulator")

# ======================================================
# SIDEBAR INPUTS
# ======================================================

st.sidebar.header("Gas Cycle Inputs")

T1 = st.sidebar.number_input("Compressor inlet temperature (K)", 250.0, 400.0, 300.0)
P1 = st.sidebar.number_input("Compressor inlet pressure (bar)", 1.0, 5.0, 1.0)
rp = st.sidebar.number_input("Pressure ratio", 2.0, 20.0, 8.0)
T3 = st.sidebar.number_input("Turbine inlet temperature (K)", 800.0, 2000.0, 1400.0)
cp = 1.005
gamma = 1.4

st.sidebar.header("HTC Steam Inputs")

h1 = st.sidebar.number_input("Boiler outlet enthalpy (kJ/kg)", 2800.0, 3600.0, 3200.0)
h2 = st.sidebar.number_input("Turbine outlet enthalpy (kJ/kg)", 1800.0, 2800.0, 2200.0)
s1 = st.sidebar.number_input("Entropy at boiler outlet (kJ/kgK)", 6.0, 9.0, 7.0)
s2 = st.sidebar.number_input("Entropy at condenser (kJ/kgK)", 6.0, 9.0, 8.2)

analyze = st.sidebar.button("Analyze Cycle")

# ======================================================
# FUNCTIONS
# ======================================================

def gas_cycle():
    T2 = T1 * rp**((gamma-1)/gamma)
    T4 = T3 / rp**((gamma-1)/gamma)

    w_comp = cp*(T2-T1)
    w_turb = cp*(T3-T4)
    w_net = w_turb - w_comp

    T = [T1, T2, T3, T4, T1]
    Hdot = [0, w_comp, w_comp, w_net, 0]

    return T, Hdot, w_net


def steam_cycle():
    s = np.linspace(s1, s2, 100)
    h_top = np.linspace(h1, h1, 100)
    h_bottom = np.linspace(h2, h2, 100)

    return s, h_top, h_bottom


# ======================================================
# ANALYSIS
# ======================================================

if analyze:

    st.success("Cycle analysis complete")

    T, Hdot, w_net = gas_cycle()
    s, h_top, h_bottom = steam_cycle()

    col1, col2 = st.columns(2)

    # ===============================
    # h-s diagram
    # ===============================
    with col1:
        st.subheader("HTC Steam Cycle (h-s Diagram)")

        fig1, ax = plt.subplots()
        ax.plot(s, h_top)
        ax.plot(s[::-1], h_bottom)
        ax.set_xlabel("Entropy (kJ/kgK)")
        ax.set_ylabel("Enthalpy (kJ/kg)")
        ax.set_title("h-s Diagram")

        st.pyplot(fig1)

        buf = io.BytesIO()
        fig1.savefig(buf, format="png")
        st.download_button("Download h-s plot", buf.getvalue(), "hs_plot.png")

    # ===============================
    # T-Hdot diagram
    # ===============================
    with col2:
        st.subheader("Gas Cycle (T-Ḣ Diagram)")

        fig2, ax = plt.subplots()
        ax.plot(Hdot, T, marker="o")
        ax.set_xlabel("Heat/Work Rate Ḣ (kJ/kg)")
        ax.set_ylabel("Temperature (K)")
        ax.set_title("T-Ḣ Diagram")

        st.pyplot(fig2)

        buf2 = io.BytesIO()
        fig2.savefig(buf2, format="png")
        st.download_button("Download T-H plot", buf2.getvalue(), "TH_plot.png")

    # ===============================
    # TABLES
    # ===============================
    st.subheader("Gas Cycle State Table")

    df = pd.DataFrame({
        "State": ["1","2","3","4"],
        "Temperature (K)": T[:4]
    })

    st.dataframe(df)

    # ===============================
    # MINI REPORT
    # ===============================
    report = f"""
AD-HTC Fuel Enhanced Cycle Report

Net gas cycle work = {w_net:.2f} kJ/kg

Steam cycle enthalpy drop = {h1-h2:.2f} kJ/kg

Plots included:
• h-s diagram
• T-Hdot diagram
"""

    st.download_button(
        "Download Text Report",
        report,
        file_name="cycle_report.txt"
    )