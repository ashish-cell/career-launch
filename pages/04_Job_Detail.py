# pages/04_Job_Detail.py

import streamlit as st
from services.job_service import get_job, increment_job_views
from services.activity_log_service import log_event


def require_login():
    if "logged_in" not in st.session_state or not st.session_state.logged_in:
        st.warning("Please log in first.")
        st.stop()
    if st.session_state.user_type != "seeker":
        st.warning("Only job seekers can view job details.")
        st.stop()


def require_job_id():
    if "selected_job_id" not in st.session_state:
        st.warning("No job selected. Go back to the search page.")
        st.stop()
    return st.session_state.selected_job_id


def main():
    require_login()
    seeker = st.session_state.user
    seeker_id = seeker["id"]

    job_id = require_job_id()

    # Get job info
    job = get_job(job_id)
    if not job:
        st.error("Job not found.")
        st.stop()

    # Increment views count
    increment_job_views(job_id)

    # Log activity
    log_event(
        user_id=seeker_id,
        user_type="seeker",
        action="view_job",
        metadata={"job_id": job_id}
    )

    st.title(job["title"])
    st.caption(f"Job #{job_id} — Posted by Recruiter #{job['recruiter_id']}")

    st.markdown("---")

    st.subheader("Job Description")
    st.write(job["description"])

    st.subheader("Required Skills")
    st.write(job["skills_required"] or "Not specified")

    st.subheader("Location")
    st.write(job["location"] or "N/A")

    st.subheader("Salary Range")
    min_sal = job.get("salary_min")
    max_sal = job.get("salary_max")
    if min_sal is None and max_sal is None:
        st.write("Not listed")
    else:
        st.write(f"{min_sal} - {max_sal}")

    st.subheader("Job Type")
    st.write(job["job_type"] or "N/A")

    st.markdown("---")

    # APPLY BUTTON
    if st.button("Apply to this Job"):
        st.session_state.apply_job_id = job_id
        st.switch_page("pages/05_Apply_To_Job.py")

    if st.button("⬅ Back to Search"):
        st.switch_page("pages/03_Job_Search.py")

    # Debug (optional)
    with st.expander("Debug Info"):
        st.write(job)
        st.write("selected_job_id:", st.session_state.get("selected_job_id"))
        st.write("apply_job_id:", st.session_state.get("apply_job_id"))


if __name__ == "__main__":
    main()
