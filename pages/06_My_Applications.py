# pages/06_My_Applications.py

import streamlit as st
from services.application_service import list_applications_for_seeker
from services.job_service import get_job


def require_login():
    if "logged_in" not in st.session_state or not st.session_state.logged_in:
        st.warning("Please log in first.")
        st.stop()
    if st.session_state.user_type != "seeker":
        st.warning("Only job seekers can view applications.")
        st.stop()


def main():
    require_login()

    seeker = st.session_state.user
    seeker_id = seeker["id"]

    st.title("📄 My Applications")

    # -------------------------------
    # Load applications
    # -------------------------------
    applications = list_applications_for_seeker(seeker_id)

    st.subheader(f"You have applied to {len(applications)} job(s).")

    if not applications:
        st.info("You have not applied to any jobs yet.")
        return

    st.markdown("---")

    # -------------------------------
    # Render each application
    # -------------------------------
    for app in applications:
        job = get_job(app["job_id"])
        if not job:
            continue  # Job might have been removed

        with st.container():
            st.markdown(f"### {job['title']} (Job #{job['id']})")

            st.write(f"**Applied On:** {app['applied_at']}")
            st.write(f"**Status:** {app['status'].capitalize()}")

            # Show recruiter's original job location and type
            st.write(f"**Location:** {job.get('location', 'N/A')}")
            st.write(f"**Job Type:** {job.get('job_type', 'N/A')}")

            # Button to revisit job details
            if st.button(
                f"View Job Details Again",
                key=f"view_{app['id']}"
            ):
                st.session_state.selected_job_id = job["id"]
                st.switch_page("pages/04_Job_Detail.py")

        st.markdown("---")

    # Optional debug
    with st.expander("Debug Information"):
        st.write(applications)


if __name__ == "__main__":
    main()
