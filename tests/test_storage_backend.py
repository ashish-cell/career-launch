# tests/test_storage_backend.py

from services.storage_backend import init_storage, insert, fetch_one, fetch_many, update

def print_section(title):
    print("\n" + "="*40)
    print(title)
    print("="*40)

def run_tests():
    print_section("Initializing storage")
    init_storage()
    print("Storage initialized successfully.")

    print_section("TEST 1: Insert job_seeker")
    seeker_id = insert("job_seekers", {
        "name": "Alice",
        "email": "alice@example.com",
        "password": "secret",
        "location": "NYC",
        "years_experience": 3,
        "skills": "Python, SQL",
        "resume_text": "Experienced backend dev."
    })
    print("Inserted seeker_id:", seeker_id)

    print_section("TEST 2: Fetch one (job seeker's email)")
    row = fetch_one("job_seekers", {"email": "alice@example.com"})
    print(row)

    print_section("TEST 3: Insert another job seeker")
    seeker_id_2 = insert("job_seekers", {
        "name": "Bob",
        "email": "bob@example.com",
        "password": "secret2",
        "location": "SF",
        "years_experience": 5,
        "skills": "Java, AWS",
        "resume_text": "Cloud engineering experience."
    })
    print("Inserted seeker_id:", seeker_id_2)

    print_section("TEST 4: Fetch many (all seekers)")
    rows = fetch_many("job_seekers", order_by="id", desc=False)
    for r in rows:
        print(r)

    print_section("TEST 5: Update Alice's skills")
    update("job_seekers", seeker_id, {"skills": "Python, SQL, Streamlit"})
    updated = fetch_one("job_seekers", {"id": seeker_id})
    print(updated)

if __name__ == "__main__":
    run_tests()
