# pages/01_🔐_Login_Register.py

import streamlit as st
from services import auth_service


def ensure_session_keys():
    """Initialize auth-related session keys if they don't exist."""
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False
    if "user_type" not in st.session_state:
        st.session_state.user_type = None
    if "user" not in st.session_state:
        st.session_state.user = None


def handle_logout():
    st.session_state.logged_in = False
    st.session_state.user_type = None
    st.session_state.user = None
    st.success("Logged out.")


def login_tab():
    st.subheader("Login")

    with st.form("login_form"):
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Login")

    if submitted:
        result = auth_service.login(email, password)
        if result is None:
            st.error("Invalid email or password.")
        else:
            st.session_state.logged_in = True
            st.session_state.user_type = result["user_type"]
            st.session_state.user = result["user"]
            st.success(f"Logged in as {result['user_type']} – {result['user']['name']}")


def seeker_register_tab():
    st.subheader("Job Seeker Registration")

    with st.form("seeker_register_form"):
        name = st.text_input("Full Name")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        location = st.text_input("Location (optional)")
        years_experience = st.number_input("Years of Experience", min_value=0, max_value=100, value=0)
        skills = st.text_area("Skills (comma-separated)")
        resume_text = st.text_area("Resume Text (optional)")

        submitted = st.form_submit_button("Register as Job Seeker")

    if submitted:
        data = {
            "name": name,
            "email": email,
            "password": password,
            "location": location,
            "years_experience": int(years_experience),
            "skills": skills,
            "resume_text": resume_text,
        }
        result = auth_service.register_job_seeker(data)
        if result["success"]:
            st.success("Job seeker registered! You can now log in.")
        else:
            st.error(result["error"])


def recruiter_register_tab():
    st.subheader("Recruiter Registration")

    with st.form("recruiter_register_form"):
        name = st.text_input("Full Name / Contact Person")
        email = st.text_input("Work Email")
        password = st.text_input("Password", type="password")
        company = st.text_input("Company Name")

        submitted = st.form_submit_button("Register as Recruiter")

    if submitted:
        data = {
            "name": name,
            "email": email,
            "password": password,
            "company": company,
        }
        result = auth_service.register_recruiter(data)
        if result["success"]:
            st.success("Recruiter registered! You can now log in.")
        else:
            st.error(result["error"])


def main():
    ensure_session_keys()

    st.title("CareerLaunch v0.9 – Login / Register")

    # If logged in, show a quick summary + logout button
    if st.session_state.logged_in:
        st.info(
            f"Currently logged in as **{st.session_state.user_type}**: "
            f"**{st.session_state.user.get('name', '')}**"
        )
        if st.button("Log out"):
            handle_logout()
        st.markdown("---")

    tab_login, tab_seeker, tab_recruiter = st.tabs(
        ["Login", "Job Seeker Register", "Recruiter Register"]
    )

    with tab_login:
        login_tab()
    with tab_seeker:
        seeker_register_tab()
    with tab_recruiter:
        recruiter_register_tab()

    # Debug section (optional; remove later if you like)
    with st.expander("Session debug (optional)"):
        st.write("logged_in:", st.session_state.logged_in)
        st.write("user_type:", st.session_state.user_type)
        st.write("user:", st.session_state.user)


if __name__ == "__main__":
    main()
