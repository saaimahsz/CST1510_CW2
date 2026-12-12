import streamlit as st

st.title("Security Incident Reporting Dashboard")
st.write("Enter a security incident and click the button to report it.")

# Text input
incident = st.text_input("Enter security incident")

# Initialise the session state counter
if "incident_count" not in st.session_state:
    st.session_state.incident_count = 0

# Increase the counter when the button is clicked
if st.button("Report incident"):
    st.session_state.incident_count += 1

# Display the current input and counter
st.write("Current incident:", incident)
st.write("Total incidents reported:", st.session_state.incident_count)
