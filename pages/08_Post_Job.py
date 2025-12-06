# pages/08_Post_Job.py

import streamlit as st
from services.job_service import create_job


def require_login():
    if "logged_in" not in st.session_state or not st.session_state.logged_in:
        st.warning("Please log in first.")
        st.stop()
    if st.session_state.user_type != "recruiter":
        st.warning("Only recruiters can post jobs.")
        st.stop()


def main():
    require_login()

    recruiter = st.session_state.user
    recruiter_id = recruiter["id"]

    st.title("Post a New Job")
    st.markdown("Fill out the details below to post a new job listing.")

    st.markdown("---")

    # ------------------------------------
    # JOB POSTING FORM
    # ------------------------------------
    with st.form("post_job_form"):
        title = st.text_input("Job Title", "")
        description = st.text_area("Job Description", "")

        skills_required = st.text_input("Required Skills (comma-separated)", "")
        location = st.text_input("Location", "")

        col1, col2 = st.columns(2)
        with col1:
            salary_min = st.number_input("Minimum Salary", min_value=0, value=0)
        with col2:
            salary_max = st.number_input("Maximum Salary", min_value=0, value=0)

        job_type = st.selectbox(
                    "Job Type",
                    ["Full-time", "Part-time", "Contract", "Temporary", "Internship"],
                    index=0
                )

        submit_btn = st.form_submit_button("Post Job")

    # ------------------------------------
    # HANDLE FORM SUBMISSION
    # ------------------------------------
    if submit_btn:
        job_data = {
            "recruiter_id": recruiter_id,
            "title": title,
            "description": description,
            "skills_required": skills_required,
            "location": location,
            "salary_min": salary_min if salary_min > 0 else None,
            "salary_max": salary_max if salary_max > 0 else None,
            "job_type": job_type,
        }

        result = create_job(job_data)

        if result["success"]:
            st.success(f"Job posted successfully! Job ID: {result['job_id']}")

            if st.button("Back to Dashboard"):
                st.switch_page("pages/07_Recruiter_Dashboard.py")
        else:
            st.error(result["error"])

    st.markdown("---")

    if st.button("⬅ Back to Dashboard"):
        st.switch_page("pages/07_Recruiter_Dashboard.py")


if __name__ == "__main__":
    main()
