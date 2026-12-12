import streamlit as st
import bcrypt

st.title("Secure Incident Management Portal")

# Initialise session state
if "users" not in st.session_state:
    st.session_state.users = {}

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""


# Register a new user
def register(username, password):
    if not username.strip() or not password:
        return False, "Username and password are required."

    if username in st.session_state.users:
        return False, "That username is already taken."

    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
    st.session_state.users[username] = hashed

    return True, "Registration successful."

# Verify login credentials
def login(username, password):
    hashed = st.session_state.users.get(username)

    if hashed is None:
        return False

    return bcrypt.checkpw(password.encode(), hashed)

# Display forms only when the user is logged out
if not st.session_state.logged_in:

    st.subheader("Register")

    with st.form("register_form"):
        new_username = st.text_input("Choose a username")
        new_password = st.text_input("Choose a password", type="password")
        register_submitted = st.form_submit_button("Register")

    if register_submitted:
        ok, message = register(new_username, new_password)

        if ok:
            st.success(message)
        else:
            st.error(message)

    st.subheader("Log in")

    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        login_submitted = st.form_submit_button("Log in")

    if login_submitted:
        if login(username, password):
            st.session_state.logged_in = True
            st.session_state.username = username
            st.rerun()
        else:
            st.error("Incorrect username or password.")

# Prevent unauthenticated access
if not st.session_state.logged_in:
    st.warning("Please log in to access the secure portal.")
    st.stop()

# Protected content
st.success(f"Welcome, {st.session_state.username}!")

st.header("Protected Incident Dashboard")
st.write("You have successfully accessed the secure portal.")
st.write("This content is only available to authenticated users.")

# Logout functionality
if st.button("Log out"):
    st.session_state.logged_in = False
    st.session_state.username = ""
    st.rerun()
