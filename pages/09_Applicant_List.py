# pages/09_Applicant_List.py

import streamlit as st
from services.application_service import list_applicants_for_job, update_application_status
from services.job_service import get_job


def require_login():
    if "logged_in" not in st.session_state or not st.session_state.logged_in:
        st.warning("Please log in first.")
        st.stop()
    if st.session_state.user_type != "recruiter":
        st.warning("Only recruiters can access this page.")
        st.stop()


def require_selected_job():
    job_id = st.session_state.get("selected_recruiter_job_id")
    if not job_id:
        st.warning("No job selected. Go to the Recruiter Dashboard and select a job.")
        st.stop()
    return job_id


def main():
    require_login()
    recruiter = st.session_state.user
    recruiter_id = recruiter["id"]

    job_id = require_selected_job()
    job = get_job(job_id)

    if not job:
        st.error("Job not found.")
        st.stop()

    # Basic authorization: ensure this job belongs to this recruiter
    if job["recruiter_id"] != recruiter_id:
        st.error("You are not allowed to view applicants for this job.")
        st.stop()

    st.title("📋 Applicants for Job")
    st.markdown(f"### {job['title']} (Job #{job_id})")
    st.caption(f"Location: {job['location'] or 'N/A'} • Type: {job['job_type'] or 'N/A'}")

    st.markdown("---")

    applicants = list_applicants_for_job(job_id)
    st.subheader(f"Total Applicants: {len(applicants)}")

    if not applicants:
        st.info("No one has applied to this job yet.")
        if st.button("⬅ Back to Recruiter Dashboard"):
            st.switch_page("pages/07_Recruiter_Dashboard.py")
        return

    # Allowed statuses (simple rule-based options)
    allowed_statuses = ["submitted", "shortlisted", "rejected", "hired"]

    # Render each applicant
    for applicant in applicants:
        with st.container():
            st.markdown(f"### {applicant['name']} (Seeker #{applicant['seeker_id']})")
            st.write(f"**Applied On:** {applicant['applied_at']}")
            st.write(f"**Current Status:** {applicant['status'].capitalize()}")

            st.write(f"**Years of Experience:** {applicant['years_experience']}")
            st.write(f"**Skills:** {applicant['skills'] or 'Not provided'}")

            with st.expander("View Resume / Note"):
                st.markdown("**Resume Text:**")
                st.write(applicant["resume_text"] or "No resume text provided.")
                st.markdown("**Applicant Note:**")
                st.write(applicant["note"] or "No note provided.")

            # Status update controls
            col1, col2 = st.columns(2)
            with col1:
                new_status = st.selectbox(
                    "Update Status",
                    allowed_statuses,
                    index=allowed_statuses.index(applicant["status"]),
                    key=f"status_{applicant['application_id']}",
                )
            with col2:
                if st.button(
                    "Save Status",
                    key=f"save_{applicant['application_id']}"
                ):
                    result = update_application_status(
                        application_id=applicant["application_id"],
                        new_status=new_status,
                    )
                    if result["success"]:
                        st.success(f"Status updated to '{new_status}'. Please refresh the page to see updates.")
                    else:
                        st.error(result["error"])

        st.markdown("---")

    if st.button("⬅ Back to Recruiter Dashboard"):
        st.switch_page("pages/07_Recruiter_Dashboard.py")

    # Debug (optional)
    with st.expander("Debug Info"):
        st.write("Job ID:", job_id)
        st.write("Applicants raw:", applicants)


if __name__ == "__main__":
    main()
