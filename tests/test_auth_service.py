from services.auth_service import register_job_seeker, register_recruiter, login
from services.storage_backend import init_storage


def print_section(title):
    print("\n" + "="*40)
    print(title)
    print("="*40)


def run_tests():
    init_storage()

    print_section("Registering new Job Seeker")
    result = register_job_seeker({
        "name": "Alice",
        "email": "alice@test.com",
        "password": "123456",
        "location": "NYC",
        "skills": "Python, SQL",
        "years_experience": 3
    })
    print(result)

    print_section("Registering Recruiter")
    result2 = register_recruiter({
        "name": "Bob",
        "email": "bob@test.com",
        "password": "abcdef",
        "company": "TechCorp"
    })
    print(result2)

    print_section("Successful Login Test")
    login_result = login("alice@test.com", "123456")
    print(login_result)

    print_section("Failed Login Test")
    failed = login("alice@test.com", "wrongpass")
    print(failed)


if __name__ == "__main__":
    run_tests()
