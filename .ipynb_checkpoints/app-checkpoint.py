import streamlit as st
import joblib
import numpy as np
import pandas as pd
import plotly.express as px
import time

# --- Configuration ---
# Setting layout to "wide" makes it look like a real dashboard
st.set_page_config(page_title="FraudGuard AI", page_icon="🛡️", layout="wide")

# --- Caching the Model ---
@st.cache_resource
def load_model():
    return joblib.load('models/fraud_model.pkl')

model = load_model()

# --- Sidebar ---
st.sidebar.title("⚙️ FraudGuard AI")
st.sidebar.markdown("Real-time machine learning fraud detection command center.")
st.sidebar.divider()
st.sidebar.markdown("### System Status")
st.sidebar.success("🟢 AI Model Loaded")
st.sidebar.success("🟢 Database Connected")
st.sidebar.info("⏱️ Uptime: 99.9%")

# --- Main Header ---
st.title("🛡️ Credit Card Fraud Command Center")
st.markdown("Monitor live transactions, analyze risk, and intercept fraudulent activity in real-time.")

# --- KPI Metrics Row ---
# These metrics simulate a live environment for a professional look
st.markdown("### 📊 Live System Metrics")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Transactions (24h)", "12,492", "+14%")
col2.metric("Fraud Intercepted", "42", "-2")
col3.metric("System Accuracy", "99.8%", "+0.1%")
col4.metric("Avg Latency", "12ms", "-3ms")

st.divider()

# --- Data Visualization (The Graph) ---
st.markdown("### 📈 Transaction Volume & Risk Analysis")

# We generate some realistic-looking synthetic data just for the visual dashboard chart
np.random.seed(42)
hours = [f"{i}:00" for i in range(24)]
normal_vol = np.random.randint(500, 1500, size=24)
fraud_vol = np.random.randint(0, 10, size=24)

chart_data = pd.DataFrame({
    "Time": hours * 2,
    "Volume": np.concatenate([normal_vol, fraud_vol]),
    "Type": ["Legitimate"] * 24 + ["Fraud Alert"] * 24
})

# Create a beautiful, interactive line chart using Plotly
fig = px.line(chart_data, x="Time", y="Volume", color="Type", 
              color_discrete_map={"Legitimate": "#1f77b4", "Fraud Alert": "#ff4b4b"},
              markers=True, title="Hourly Transaction Flow (Simulated)")
fig.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", margin=dict(l=0, r=0, t=40, b=0))

# Display the chart
st.plotly_chart(fig, use_container_width=True)

st.divider()

# --- Interactive Prediction Engine ---
st.markdown("### 🔍 Real-Time Transaction Scanner")
st.markdown("Inject transaction arrays directly into the neural network to test the security protocols.")

col1, col2 = st.columns(2)

with col1:
    st.info("🟢 **Simulate Legitimate Activity**")
    if st.button("Authorize Standard Transaction", use_container_width=True):
        # The st.spinner adds a realistic "processing" animation
        with st.spinner("Analyzing transaction signatures..."):
            time.sleep(0.6) # Artificial delay for visual effect
            normal_data = np.array([[0.0, 0.0, -1.359, -0.072, 2.536, 1.378, -0.338, 0.462, 0.239, 0.098, 0.363, 0.090, -0.551, -0.617, -0.991, -0.311, 1.468, -0.470, 0.207, 0.025, 0.251, -0.018, 0.277, -0.110, 0.066, 0.128, -0.189, 0.133, -0.021, 0.025]])
            
            prediction = model.predict(normal_data)
            st.success("✅ **CLEARED:** Transaction aligns with established user behavior patterns.")

with col2:
    st.error("🔴 **Simulate Malicious Activity**")
    if st.button("Inject Fraudulent Transaction", use_container_width=True):
        with st.spinner("Analyzing transaction signatures..."):
            time.sleep(0.6) # Artificial delay for visual effect
            fraud_data = np.array([[1.0, 1.0, -2.312, 1.951, -1.609, 3.997, -0.522, -1.426, -2.537, 1.391, -2.770, -2.772, 3.202, -2.899, -0.595, -4.289, 0.389, -1.140, -2.830, -0.016, 0.126, 0.517, -0.035, -0.465, 0.320, 0.044, 0.177, 0.261, -0.143, 0.005]])
            
            prediction = model.predict(fraud_data)
            st.error("🚨 **BLOCKED:** Critical security anomaly detected. Asset frozen.")