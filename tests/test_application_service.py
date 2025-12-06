from services.application_service import (
    submit_application,
    list_applications_for_seeker,
    list_applicants_for_job,
    update_application_status,
)
from services.job_service import create_job
from services.auth_service import register_job_seeker, register_recruiter
from services.storage_backend import init_storage

def print_section(t):
    print("\n" + "="*40 + "\n" + t + "\n" + "="*40)


def run_tests():
    init_storage()

    print_section("Creating recruiter + job seeker")
    recruiter = register_recruiter({
        "name": "Bob3",
        "email": "bob23@company.com",
        "password": "abc123",
        "company": "TechCorp"
    })
    print("DEBUG recruiter:", recruiter)  # Add this line

    seeker = register_job_seeker({
        "name": "Alice23",
        "email": "alice23@user.com",
        "password": "123456",
        "skills": "Python",
        "years_experience": 3
    })

    recruiter_id = recruiter["recruiter_id"]
    seeker_id = seeker["seeker_id"]

    print_section("Creating job")
    job = create_job({
        "recruiter_id": recruiter_id,
        "title": "Python Developer",
        "description": "Backend work.",
        "skills_required": "Python",
        "location": "Remote"
    })
    job_id = job["job_id"]
    print(job)

    print_section("Submitting application")
    app = submit_application({
        "job_id": job_id,
        "seeker_id": seeker_id,
        "note": "I am a great fit."
    })
    print(app)

    print_section("Listing applications for seeker")
    print(list_applications_for_seeker(seeker_id))

    print_section("Listing applicants for job")
    print(list_applicants_for_job(job_id))

    print_section("Updating application status")
    res = update_application_status(
        application_id=app["application_id"],
        new_status="shortlisted"
    )
    print(res)

    print_section("Applicants after update")
    print(list_applicants_for_job(job_id))


if __name__ == "__main__":
    run_tests()
