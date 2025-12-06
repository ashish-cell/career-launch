# pages/07_Recruiter_Dashboard.py

import streamlit as st
from services.job_service import list_jobs
from services.application_service import list_applicants_for_job


def require_login():
    if "logged_in" not in st.session_state or not st.session_state.logged_in:
        st.warning("Please log in first.")
        st.stop()
    if st.session_state.user_type != "recruiter":
        st.warning("Only recruiters can access this page.")
        st.stop()


def main():
    require_login()

    recruiter = st.session_state.user
    recruiter_id = recruiter["id"]

    st.title("🏢 Recruiter Dashboard")
    st.subheader(f"Welcome, {recruiter['name']}")

    st.markdown("---")

    # ------------------------------------------------
    # FETCH JOBS POSTED BY THIS RECRUITER
    # ------------------------------------------------
    all_jobs = list_jobs()  # gets all jobs
    recruiter_jobs = [job for job in all_jobs if job["recruiter_id"] == recruiter_id]

    st.subheader(f"Your Jobs ({len(recruiter_jobs)})")

    if not recruiter_jobs:
        st.info("You have not posted any jobs yet.")
        if st.button("Post Your First Job"):
            st.switch_page("pages/08_Post_Job.py")
        return

    # Shortcuts
    if st.button("➕ Post a New Job"):
        st.switch_page("pages/08_Post_Job.py")

    st.markdown("---")

    # ------------------------------------------------
    # DISPLAY EACH JOB WITH BASIC STATS
    # ------------------------------------------------
    for job in recruiter_jobs:
        applicants = list_applicants_for_job(job["id"])
        num_applicants = len(applicants)

        with st.container():
            st.markdown(f"### {job['title']} (Job #{job['id']})")

            st.write(f"**Location:** {job.get('location', 'N/A')}  •  **Type:** {job.get('job_type', 'N/A')}")
            st.write(f"**Applicants:** {num_applicants}  •  **Views :** {job.get('views_count', 0)}")

            st.markdown("---")  # horizontal line               
            if st.button(
                f"View Applicants",
                key=f"view_applicants_{job['id']}"
            ):
                st.session_state.selected_recruiter_job_id = job["id"]
                st.switch_page("pages/09_Applicant_List.py")

    st.markdown("---")

if __name__ == "__main__":
    main()
    