"""
LAYOUT AND CACHING
=====================
Organising a page that has more than one thing on it, and not re-fetching
slow data on every single rerun.
Run:  streamlit run 01_layout_and_caching.py
"""

import streamlit as st
import pandas as pd
import time

# --- 0. Page config - the very first Streamlit command, always -----------

st.set_page_config(page_title="Network Security Dashboard")


# --- 1. Columns - side by side, not stacked -----------------------

left, right = st.columns(2)
left.metric("Online", 11)
right.metric("Offline", 1)


# --- 2. Sidebar - great for filters, keeps the main page clean ---------

st.sidebar.title("Filters")
region = st.sidebar.selectbox("Region", ["UK", "EU", "US"])


# --- 3. Tabs - grouping related views without a second page --------

tab1, tab2 = st.tabs(["Overview", "Details"])
tab1.write("Summary goes here.")
tab2.write("Detailed data goes here.")


# --- 4. Expander - hides detail until someone actually wants it ---------

with st.expander("Advanced options"):
    st.write("Extra settings that most people will not need to see.")


# --- 4b. A quick chart, straight from a DataFrame ---------------------
# No separate plotting library needed for something this simple.

chart_data = pd.DataFrame({"open_issues": [4, 1, 9]}, index=["repo-a", "repo-b", "repo-c"])
st.bar_chart(chart_data)


# --- 4c. Two widgets that look identical need a key -----------------------
# Streamlit tracks a widget by its type, label and position. Two identical
# st.button("Click me") calls crash with StreamlitDuplicateElementId - a
# unique key= (or a different label) tells them apart.

st.button("Click me", key="click_left")
st.button("Click me", key="click_right")


# --- 5. @st.cache_data - slow work runs ONCE, then reuses the result -----
# Every rerun would otherwise repeat this "slow" load - cache makes it fast
# after the first run. The cache clears automatically if the input changes.

@st.cache_data
def slow_load(n):
    time.sleep(1)     # pretend this is a real, slow operation
    return pd.DataFrame({"x": range(n)})

df = slow_load(5)     # slow the first time this specific n is used, instant after
st.dataframe(df)


# --- 6. Same idea, three fields ---------------------------------------------
# Sidebar filters, columns and cache already ran above - three domains reusing them.

st.sidebar.selectbox("Dataset category", ["survey", "logs"])                     # AI / Data Science
tab_overview, tab_by_group = st.tabs(["Overview", "By group"])
tab_overview.write("Dataset-level summary here.")

sev_tab_high, sev_tab_low = st.tabs(["High severity", "Low severity"])           # Cyber Security
sev_tab_high.write("Incidents needing attention now.")

@st.cache_data
def refresh_feed():
    return pd.DataFrame({"ip": ["10.0.0.5"], "severity": ["high"]})

st.dataframe(refresh_feed())

env_col1, env_col2 = st.columns(2)                                                # IT
env_col1.metric("CPU %", 42)
env_col2.metric("Disk %", 87)


# --- TRY IT ------------------------------------------------------------------

# Your turn 1 - Cybersecurity metrics
# 1. Put two st.metric() calls side by side using st.columns(2).

st.header("Network Security Overview")

left, right = st.columns(2)

left.metric("Secure Devices", 18)
right.metric("Flagged Devices", 3)

# Your turn 1b - Security incident chart

st.subheader("Security Incidents by Device")

security_data = pd.DataFrame(
    {"Incidents": [5, 12, 3, 8]},
    index=["Firewall", "Server", "Router", "Workstation"]
)

st.bar_chart(security_data["Incidents"])

# Completed in Your turn 1 above.
# Used st.columns(2) to display two metrics side by side.
# Secure Devices: 18
# Flagged Devices: 3
# Tested successfully in the Streamlit application.

# 2. Add a second cached function and confirm it is only slow on its first
#    call, not every rerun.

st.header("Cached Security Incident Report")

@st.cache_data
def load_security_incidents():
    time.sleep(2)

    return pd.DataFrame({
        "Device": ["Firewall", "Server", "Router"],
        "Incidents": [5, 12, 3],
        "Severity": ["Medium", "High", "Low"]
    })

start_time = time.perf_counter()

incident_data = load_security_incidents()

elapsed_time = time.perf_counter() - start_time

st.dataframe(incident_data)

st.write(f"Loading time: {elapsed_time:.4f} seconds")

st.button("Test cached reload", key="cache_test")

# Caching test results

# First load: 2.0074 seconds (cache miss).
# Second load: 0.0002 seconds (cache hit).
# Loading time reduced by approximately 99.99%.
# The cached function reused its stored result.

# 3. Explain, in one sentence, what happens to the cache if slow_load(5) is
#    called again with a different number, like slow_load(10).

# Calling slow_load(10) creates a cache miss because
# the argument is different, so Streamlit executes
# the function and caches the new result separately.

# 4. Delete the key= from one of the two "Click me" buttons and run this
#    file again - read the error Streamlit shows on the page, then put it
#    back.

# Removed both button keys to reproduce
# the StreamlitDuplicateElementId error.

# Restored unique keys to resolve the error.
# The application ran successfully afterwards.