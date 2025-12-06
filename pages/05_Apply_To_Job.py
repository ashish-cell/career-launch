# pages/05_Apply_To_Job.py

import streamlit as st
from services.job_service import get_job
from services.application_service import submit_application


def require_login():
    if "logged_in" not in st.session_state or not st.session_state.logged_in:
        st.warning("You must log in first.")
        st.stop()
    if st.session_state.user_type != "seeker":
        st.warning("Only job seekers can apply to jobs.")
        st.stop()


def require_apply_job_id():
    if "apply_job_id" not in st.session_state:
        st.warning("No job selected for application.")
        st.stop()
    return st.session_state.apply_job_id


def main():
    require_login()
    seeker = st.session_state.user
    seeker_id = seeker["id"]

    job_id = require_apply_job_id()
    job = get_job(job_id)

    if not job:
        st.error("Job not found.")
        st.stop()

    # ------------------------------------------------
    # PAGE HEADER
    # ------------------------------------------------
    st.title("Apply to Job")
    st.markdown(f"### {job['title']} (Job #{job_id})")
    st.caption(f"Location: {job['location'] or 'N/A'}  •  Type: {job['job_type'] or 'N/A'}")

    st.markdown("---")

    # ------------------------------------------------
    # APPLICATION FORM
    # ------------------------------------------------
    st.subheader("Application Form")

    with st.form("apply_form"):
        note = st.text_area("Note to Recruiter (optional):", "")
        resume_text = st.text_area("Resume Text (optional):", "")

        submit_btn = st.form_submit_button("Submit Application")

    # ------------------------------------------------
    # SUBMIT ACTION
    # ------------------------------------------------
    if submit_btn:
        data = {
            "job_id": job_id,
            "seeker_id": seeker_id,
            "note": note,
            "resume_filename": resume_text,   # storing resume text directly for simplicity
        }

        result = submit_application(data)

        if not result["success"]:
            st.error(result["error"])  # e.g., "You have already applied to this job"
            return

        st.success("Application submitted successfully!")

        # After applying, clear apply job ID
        st.session_state.pop("apply_job_id", None)

        # Redirect button
        if st.button("Go to My Applications"):
            st.switch_page("pages/06_My_Applications.py")

    # ------------------------------------------------
    # BACK BUTTON
    # ------------------------------------------------
    if st.button("⬅ Back to Job Detail"):
        st.session_state.selected_job_id = job_id
        st.switch_page("pages/04_Job_Detail.py")


if __name__ == "__main__":
    main()
