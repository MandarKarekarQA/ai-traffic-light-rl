import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="AI Traffic Light Controller",
    page_icon="🚦",
    layout="centered"
)

st.title("AI Traffic Light Controller 🚦")

st.write(
    """
    This is a simplified Reinforcement Learning traffic-light project demo.
    Use the sliders to change traffic queue levels and see which direction
    should get the green light.
    """
)

st.info(
    "Goal: reduce traffic congestion by choosing the road with the higher queue."
)

ns_queue = st.slider("North/South Queue", min_value=0, max_value=30, value=10)
ew_queue = st.slider("East/West Queue", min_value=0, max_value=30, value=10)

if ns_queue > ew_queue:
    decision = "North/South GREEN"
    reason = "North/South has more waiting cars."
elif ew_queue > ns_queue:
    decision = "East/West GREEN"
    reason = "East/West has more waiting cars."
else:
    decision = "Either direction can be GREEN"
    reason = "Both roads have equal queue length."

st.subheader("Current Traffic State")

col1, col2 = st.columns(2)

with col1:
    st.metric("North/South Queue", ns_queue)

with col2:
    st.metric("East/West Queue", ew_queue)

traffic_data = pd.DataFrame({
    "Direction": ["North/South", "East/West"],
    "Queue Length": [ns_queue, ew_queue]
})

st.bar_chart(
    traffic_data,
    x="Direction",
    y="Queue Length"
)

st.success(f"AI Decision: {decision}")

st.write(f"Reason: {reason}")

st.caption(
    "Note: This UI demonstrates the traffic decision logic. "
    "The project also includes a Q-learning training script and reward visualization."
)