import streamlit as st

st.set_page_config(page_title="Security Dashboard")

st.title("Security Dashboard")
st.write("Network security monitoring overview.")

# Retrieve the shared visit counter
visits = st.session_state.get("visits", 0)

st.metric("Home Page Visits", visits)

# Display example security metrics
left, right = st.columns(2)

left.metric("Secure Devices", 18)
right.metric("Flagged Devices", 3)

st.warning("3 devices require further investigation.")
