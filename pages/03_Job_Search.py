# pages/03_Job_Search.py

import streamlit as st
from services.job_service import list_jobs, search_jobs
from services.activity_log_service import log_event


def require_login():
    if "logged_in" not in st.session_state or not st.session_state.logged_in:
        st.warning("Please log in first.")
        st.stop()
    if st.session_state.user_type != "seeker":
        st.warning("Only job seekers can search for jobs.")
        st.stop()


def main():
    require_login()
    seeker = st.session_state.user
    seeker_id = seeker["id"]

    st.title("🔍 Job Search")
    st.markdown("Use keywords and simple filters to browse available jobs.")

    # -------------------------------
    # Filters section
    # -------------------------------
    keyword = st.text_input("Search by keyword (title or description):", "")

    with st.expander("Filters"):
        location = st.text_input("Location (exact match):")
        job_type = st.text_input("Job Type (Full-time, Part-time, Contract):")

        col1, col2 = st.columns(2)
        with col1:
            salary_min = st.number_input("Minimum Salary", min_value=0, value=0)
        with col2:
            salary_max = st.number_input("Maximum Salary", min_value=0, value=0)

        apply_filters = st.button("Apply Filters")

    # Build filters dict for service
    filters = {}
    if location:
        filters["location"] = location
    if job_type:
        filters["job_type"] = job_type
    if salary_min > 0:
        filters["salary_min"] = salary_min
    if salary_max > 0:
        filters["salary_max"] = salary_max

    # -------------------------------
    # Decide what to show
    # -------------------------------
    if keyword.strip():
        # Search with keyword + filters
        results = search_jobs(keyword, filters)
        log_event(seeker_id, "seeker", "search", {"keyword": keyword, "filters": filters})

    elif apply_filters:
        # Only filters applied
        results = list_jobs(filters)
        log_event(seeker_id, "seeker", "search", {"keyword": None, "filters": filters})

    else:
        # Default: show all jobs
        results = list_jobs()

    st.markdown("---")
    st.subheader(f"Results ({len(results)})")

    if not results:
        st.info("No jobs found. Try changing your keyword or filters.")
        return

    # -------------------------------
    # Render job list
    # -------------------------------
    for job in results:
        with st.container():
            st.markdown(f"### {job['title']} (Job #{job['id']})")
            st.write(job["description"][:200] + "...")
            st.write(f"**Location:** {job['location'] or 'N/A'}")
            st.write(f"**Job Type:** {job['job_type'] or 'N/A'}")
            st.write(f"**Salary:** {job['salary_min']} - {job['salary_max']}")
            st.write(f"**Views:** {job['views_count']}")

            if st.button(f"View Details", key=f"job_{job['id']}"):
                st.session_state.selected_job_id = job["id"]
                st.switch_page("pages/04_Job_Detail.py")

        st.markdown("---")


if __name__ == "__main__":
    main()
