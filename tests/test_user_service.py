from services.user_service import (
    get_job_seeker,
    update_job_seeker,
    get_recruiter,
    update_recruiter,
)
from services.auth_service import register_job_seeker, register_recruiter
from services.storage_backend import init_storage


def print_section(title):
    print("\n" + "=" * 40)
    print(title)
    print("=" * 40)


def run_tests():
    init_storage()

    print_section("Registering sample users")
    seeker = register_job_seeker({
        "name": "Alice45",
        "email": "alice45@user.com",
        "password": "pass123",
        "skills": "Python",
        "years_experience": 2
    })

    recruiter = register_recruiter({
        "name": "Bob56",
        "email": "bob56@company.com",
        "password": "xyz",
        "company": "TechCorp"
    })

    seeker_id = seeker["seeker_id"]
    recruiter_id = recruiter["recruiter_id"]

    print_section("Get job seeker before update")
    print(get_job_seeker(seeker_id))

    print_section("Update job seeker profile")
    updated_seeker = update_job_seeker(seeker_id, {
        "skills": "Python, SQL",
        "years_experience": 3,
        "location": "Remote"
    })
    print(updated_seeker)

    print_section("Get recruiter before update")
    print(get_recruiter(recruiter_id))

    print_section("Update recruiter profile")
    updated_recruiter = update_recruiter(recruiter_id, {
        "company": "MegaCorp",
        "name": "Robert"
    })
    print(updated_recruiter)


if __name__ == "__main__":
    run_tests()
