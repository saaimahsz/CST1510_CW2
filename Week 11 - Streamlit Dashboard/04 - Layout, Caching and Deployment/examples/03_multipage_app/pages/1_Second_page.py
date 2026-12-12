"""
pages/1_Second_page.py - a second page. It can read what the home page stored in session_state.
"""

import streamlit as st

st.set_page_config(page_title="Second page")
st.title("Second page")

# Prevent access until at least one visit is counted
if st.session_state.get("visits", 0) <= 0:
    st.info("Go to the home page and press the button first.")
    st.stop()

st.write("Visits counted on the home page:", st.session_state["visits"])

# --- TRY IT ------------------------------------------------------------------
# 1. Add a third page called 2_Third_page.py and look at the menu.

# Created a third page called 2_Security_dashboard.py.
# The new page appeared automatically in the navigation menu.
# Shared session state was successfully accessed across pages.

# 2. Make this page call st.stop() unless st.session_state["visits"] is above 0.

# Added st.stop() to prevent further execution when visits
# are equal to 0.
# Tested with 0 visits: information message displayed
# and the visit count remained hidden.
# Tested with 3 visits: the correct visit count was displayed.
# Both conditions worked as expected.
