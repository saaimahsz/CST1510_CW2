"""
A STREAMLIT CHAT PAGE
=========================
st.chat_input is the message box, st.chat_message draws one speech bubble, and
st.session_state keeps the conversation between reruns. The answer comes from a
function, so this file works with no key (it just echoes). Replace answer() with a
real call to the API when you have a key.
Run:  streamlit run 04_streamlit_chat_page.py
"""

import streamlit as st


def answer(question, history):
    """Stand-in for the AI. Your project's app_model/ai.py provides the real one."""
    return f"(echo) You asked: {question}. There are {len(history)} earlier messages."


st.title("Chat")

if "chat" not in st.session_state:
    st.session_state["chat"] = []          # a list of {"role": ..., "content": ...}

# TRY IT 2 - Clear conversation history
if st.button("Clear chat"):
    st.session_state["chat"] = []
    st.rerun()

# 1. Draw the conversation so far
for message in st.session_state["chat"]:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# 2. When the user sends a message, answer it and remember both sides
question = st.chat_input("Ask a question")
if question:
    with st.chat_message("user"):
        st.write(question)
    reply = answer(question, st.session_state["chat"])
    with st.chat_message("assistant"):
        st.write(reply)
    st.session_state["chat"] += [
        {"role": "user", "content": question},
        {"role": "assistant", "content": reply},
    ]


# --- TRY IT ------------------------------------------------------------------
# 1. Ask two questions and check the second reply counts two earlier messages.

# Asked two cyber security-related questions.
# The first reply counted 0 earlier messages.
# The second reply counted 2 earlier messages.
# Result: PASS - conversation history was retained.

# 2. Add a "Clear chat" button that sets st.session_state["chat"] back to an empty list.

# Added a Clear chat button to reset the conversation history.
# Tested the button and confirmed that previous messages disappeared.
# A new question returned 0 earlier messages.
# Result: PASS - conversation history was successfully reset.
# No application errors occurred.
