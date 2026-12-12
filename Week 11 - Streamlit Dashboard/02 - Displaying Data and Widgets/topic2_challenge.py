import pandas as pd
import streamlit as st

st.title("Network Device Filtering Dashboard")
st.write("Filter network devices by type and minimum open issues.")

# Create a sample network device DataFrame
df = pd.DataFrame({
    "name": ["Firewall-01", "Router-02", "Switch-03",
             "AP-04", "Server-05", "Router-06"],
    "type": ["firewall", "router", "switch",
             "access point", "server", "router"],
    "open_issues": [5, 0, 2, 0, 8, 12]
})

# Create dynamic filtering options
options = ["all"] + sorted(df["type"].unique())
chosen_type = st.selectbox("Device type", options)

# Create a numeric threshold slider
threshold = st.slider("Minimum open issues", 0, 20, 0)

# Combine both filtering conditions
filtered = df[
    ((df["type"] == chosen_type) | (chosen_type == "all"))
    & (df["open_issues"] >= threshold)
]

# Display the number of matching devices
st.metric("Matching devices", len(filtered))

# Handle empty results
if filtered.empty:
    st.warning("No devices match these filters.")
else:
    st.dataframe(filtered, hide_index=True)
