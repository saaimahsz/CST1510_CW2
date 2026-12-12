import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Network Security Dashboard",
    layout="wide"
)

st.title("Network Security Dashboard")
st.write("Monitor and filter network security incidents.")


# Cache the security incident dataset
@st.cache_data
def load_security_data():
    return pd.DataFrame({
        "Device": ["Firewall", "Server", "Router", "Workstation"],
        "Incidents": [5, 12, 3, 8],
        "Severity": ["Medium", "High", "Low", "High"]
    })


df = load_security_data()


# Sidebar filter
st.sidebar.header("Security Filters")

severity = st.sidebar.selectbox(
    "Select incident severity",
    ["All", "High", "Medium", "Low"]
)

if severity == "All":
    filtered_df = df
else:
    filtered_df = df[df["Severity"] == severity]


# Display security metrics side by side
col1, col2, col3 = st.columns(3)

col1.metric("Monitored Devices", len(filtered_df))
col2.metric("Total Incidents", int(filtered_df["Incidents"].sum()))
col3.metric(
    "High Severity Devices",
    int((filtered_df["Severity"] == "High").sum())
)


# Display filtered security data
st.subheader("Security Incident Report")
st.dataframe(filtered_df)


# Display incident chart
st.subheader("Security Incidents by Device")
st.bar_chart(filtered_df.set_index("Device")["Incidents"])


# Display security status
if (filtered_df["Severity"] == "High").any():
    st.warning("High-severity incidents require further investigation.")
else:
    st.success("No high-severity incidents in the selected data.")
