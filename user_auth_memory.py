import streamlit as st

# --------------------------
# Simple in-memory "database"
# --------------------------
if "users" not in st.session_state:
    st.session_state.users = {"admin": "admin123"}  # default user


if "authenticated" not in st.session_state:
    st.session_state.authenticated = False
if "username" not in st.session_state:
    st.session_state.username = None


# --------------------------
# Helper functions
# --------------------------
def login(username, password):
    if username in st.session_state.users and st.session_state.users[username] == password:
        st.session_state.authenticated = True
        st.session_state.username = username
        st.success(f"Welcome, {username}!")
    else:
        st.error("Invalid username or password")


def signup(username, password):
    if username in st.session_state.users:
        st.warning("Username already exists. Please choose another.")
    else:
        st.session_state.users[username] = password
        st.success("Signup successful! You can now log in.")


def logout():
    st.session_state.authenticated = False
    st.session_state.username = None
    st.experimental_rerun()


# --------------------------
# UI
# --------------------------
st.set_page_config(page_title="Auth Demo", page_icon="🔐")

st.title("PERSONALIZED LEARNING COACH")

if not st.session_state.authenticated:
    tab_login, tab_signup = st.tabs(["Login", "Sign Up"])

    with tab_login:
        st.subheader("Login to your account")
        username = st.text_input("Username", key="login_user")
        password = st.text_input("Password", type="password", key="login_pass")

        if st.button("Login"):
            login(username, password)

    with tab_signup:
        st.subheader("Create a new account")
        new_user = st.text_input("Choose a username", key="signup_user")
        new_pass = st.text_input("Choose a password", type="password", key="signup_pass")

        if st.button("Sign Up"):
            signup(new_user, new_pass)

else:
    st.success(f"✅ You are logged in as **{st.session_state.username}**")
    if st.button("Logout"):
        logout()

    # Protected content
    st.write("### 🎉 Welcome to your dashboard!")
    st.write("You can now access protected content here.")
