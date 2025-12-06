import streamlit as st
from services.user_service import get_job_seeker, update_job_seeker


def require_login():
    if "logged_in" not in st.session_state or not st.session_state.logged_in:
        st.warning("Please log in first.")
        st.stop()
    if st.session_state.user_type != "seeker":
        st.warning("This page is only for job seekers.")
        st.stop()


def main():
    require_login()

    st.title("Edit Profile")

    user = st.session_state.user
    seeker_id = user["id"]

    record = get_job_seeker(seeker_id)

    with st.form("edit_profile_form"):
        name = st.text_input("Name", record["name"])
        location = st.text_input("Location", record.get("location", ""))
        years = st.number_input("Years of Experience", min_value=0, max_value=100,
                                value=record.get("years_experience", 0))
        skills = st.text_area("Skills (comma-separated)", record.get("skills", ""))
        resume_text = st.text_area("Resume Text", record.get("resume_text", ""))

        submitted = st.form_submit_button("Save Changes")

    if submitted:
        updates = {
            "name": name,
            "location": location,
            "years_experience": int(years),
            "skills": skills,
            "resume_text": resume_text,
        }
        updated = update_job_seeker(seeker_id, updates)
        if updated:
            st.success("Profile updated successfully.")
            # also update session copy
            st.session_state.user = updated
        else:
            st.error("Error updating profile.")


if __name__ == "__main__":
    main()
