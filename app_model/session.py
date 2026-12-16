"""
session.py - Week 11: remember who is logged in.
(st.session_state survives page reruns.)
"""

import streamlit as st


def init_session():
    """Make sure the three login values exist."""
    if "logged_in" not in st.session_state:
        st.session_state["logged_in"] = False

    if "username" not in st.session_state:
        st.session_state["username"] = ""

    if "role" not in st.session_state:
        st.session_state["role"] = ""


def log_in(username, role):
    st.session_state["logged_in"] = True
    st.session_state["username"] = username
    st.session_state["role"] = role


def log_out():
    st.session_state["logged_in"] = False
    st.session_state["username"] = ""
    st.session_state["role"] = ""

    # Clear AI conversation history to protect user privacy.
    st.session_state.pop("chat", None)


def require_login():
    """Protect pages that require authentication."""
    init_session()

    if not st.session_state["logged_in"]:
        st.warning("Please log in first: go to the Home page.")
        st.stop()

    st.sidebar.write(
        f"Logged in as **{st.session_state['username']}**"
    )
    