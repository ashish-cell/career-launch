from services.activity_log_service import log_event
from services.storage_backend import fetch_many, init_storage


def print_section(title):
    print("\n" + "="*40)
    print(title)
    print("="*40)


def run_tests():
    print_section("Initializing storage")
    init_storage()

    print_section("TEST 1: Log one event")
    log_id = log_event(
        user_id=1,
        user_type="seeker",
        action="search",
        metadata={"keyword": "python"}
    )
    print("Created log_id:", log_id)

    print_section("TEST 2: Fetch all logs")
    logs = fetch_many("activity_log", order_by="id", desc=False)
    for log in logs:
        print(log)


if __name__ == "__main__":
    run_tests()
