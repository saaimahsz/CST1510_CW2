"""
DISPLAYING DATA
=================
Turning a DataFrame into something someone else can actually read.
Run:  streamlit run 01_displaying_data.py
"""

import streamlit as st
import pandas as pd

df = pd.DataFrame({
    "name": ["Router-A", "Switch-1", "AP-Lobby"],
    "open_issues": [12, 3, 0],
    "status": ["WARNING", "OK", "OK"],
})

# --- 1. st.dataframe - interactive, sortable, scrollable -----------

st.dataframe(df)


# --- 2. st.table - static, simpler, no sorting ---------------------

st.table(df.head(2))


# --- 3. st.metric - a big headline number, with an optional delta -----

st.metric("Devices online", 11, delta=-1)


# --- 4. Status messages - colour-coded, instantly readable ---------

st.success("All systems normal")
st.warning("1 device needs attention")
st.error("Firewall unreachable")


# --- TRY IT ------------------------------------------------------------------
# 1. Build a small DataFrame of your own and display it with st.dataframe().

st.header("Network Security Overview")

security_df = pd.DataFrame({
    "name": ["Firewall-01", "Router-02", "Switch-03", "AP-04", "Server-05"],
    "type": ["firewall", "router", "switch", "access point", "server"],
    "open_issues": [5, 0, 2, 0, 8],
    "flagged": [True, False, True, False, True]
})

st.dataframe(security_df)

# 2. Show a metric for how many rows are flagged in your DataFrame.

flagged_count = int(security_df["flagged"].sum())

st.metric("Flagged devices", flagged_count)

# 3. Use st.success/st.warning/st.error to report your flagged count,
#    choosing the right one based on whether it is 0 or more than 0.

if flagged_count == 0:
    st.success("All systems normal.")
else:
    st.warning(f"{flagged_count} devices need attention.")
