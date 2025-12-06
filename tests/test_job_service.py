from services.job_service import create_job, list_jobs, get_job, search_jobs, increment_job_views
from services.storage_backend import init_storage

def print_section(t):
    print("\n" + "="*40 + "\n" + t + "\n" + "="*40)


def run_tests():
    init_storage()

    print_section("Create Job 1")
    j1 = create_job({
        "recruiter_id": 1,
        "title": "Python Backend Developer",
        "description": "We need someone strong in Python + SQL.",
        "skills_required": "Python, SQL",
        "location": "NYC",
        "salary_min": 80000,
        "salary_max": 120000,
        "job_type": "Full-time"
    })
    print(j1)

    print_section("Create Job 2")
    j2 = create_job({
        "recruiter_id": 1,
        "title": "Frontend React Engineer",
        "description": "React work for dashboards.",
        "skills_required": "React, JS",
        "location": "SF",
        "salary_min": 90000,
        "salary_max": 140000,
        "job_type": "Full-time"
    })
    print(j2)

    print_section("List All Jobs")
    print(list_jobs())

    print_section("Search for 'python'")
    print(search_jobs("python"))

    print_section("Get Job 1")
    print(get_job(1))

    print_section("Increment views for Job 1 twice")
    increment_job_views(1)
    increment_job_views(1)
    print(get_job(1))


if __name__ == "__main__":
    run_tests()
