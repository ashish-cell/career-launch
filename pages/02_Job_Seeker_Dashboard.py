# pages/02_Job_Seeker_Dashboard.py

import streamlit as st
from services.user_service import get_job_seeker


def require_login():
    """Redirect user to login if not logged in or wrong user type."""
    if "logged_in" not in st.session_state or not st.session_state.logged_in:
        st.warning("Please log in first.")
        st.stop()

    if st.session_state.user_type != "seeker":
        st.warning("This page is only for job seekers.")
        st.stop()


def main():
    require_login()

    st.title("Job Seeker Dashboard")

    user = st.session_state.user
    seeker_id = user["id"]

    # Refresh user from DB (in case profile was updated)
    seeker_record = get_job_seeker(seeker_id)

    st.subheader(f"Welcome, {seeker_record['name']} 👋")

    st.markdown("---")

    # Basic info section
    st.subheader("Your Profile")
    st.write(f"**Location:** {seeker_record.get('location', '') or 'Not set'}")
    st.write(f"**Years of Experience:** {seeker_record.get('years_experience', 0)}")
    st.write(f"**Skills:** {seeker_record.get('skills', '') or 'No skills listed'}")

    st.markdown("---")

    # Navigation shortcuts
    st.subheader("Actions")

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("🔍 Search Jobs"):
            st.switch_page("pages/03_Job_Search.py")

    with col2:
        if st.button("📄 My Applications"):
            st.switch_page("pages/06_My_Applications.py")

    with col3:
        if st.button("✏️ Edit Profile"):
            st.switch_page("pages/10_Edit_Seeker_Profile.py")  # we'll create this later

    st.markdown("---")

    # Optional debug
    with st.expander("Session Debug (optional)"):
        st.write(st.session_state)


if __name__ == "__main__":
    main()
