import logging
from datetime import datetime

from utils.password_utils import hash_password, verify_password
from services.storage_backend import insert, fetch_one
from services.activity_log_service import log_event

logger = logging.getLogger(__name__)


# ------------------------------------------------------------
# Register Job Seeker
# ------------------------------------------------------------
def register_job_seeker(data: dict) -> dict:
    """
    Create a new job seeker account.
    Business rules:
        - Required fields must exist
        - Email must be unique
    """
    logger.info("Registering job seeker email=%s", data.get("email"))

    required = ["name", "email", "password"]
    for r in required:
        if not data.get(r):
            return {"success": False, "error": f"{r} is required"}

    # Check uniqueness
    existing = fetch_one("job_seekers", {"email": data["email"]})
    if existing:
        return {"success": False, "error": "Email already registered"}

    record = {
        "name": data["name"],
        "email": data["email"],
        "password": hash_password(data["password"]),
        "location": data.get("location", ""),
        "years_experience": data.get("years_experience", 0),
        "skills": data.get("skills", ""),
        "resume_text": data.get("resume_text", "")
    }

    new_id = insert("job_seekers", record)

    log_event(new_id, "seeker", "register", metadata={"email": data["email"]})

    return {"success": True, "seeker_id": new_id}
    

# ------------------------------------------------------------
# Register Recruiter
# ------------------------------------------------------------
def register_recruiter(data: dict) -> dict:
    """
    Create a new recruiter account.
    Business rules:
        - Required fields must exist
        - Email must be unique
    """
    logger.info("Registering recruiter email=%s", data.get("email"))

    required = ["name", "email", "password"]
    for r in required:
        if not data.get(r):
            return {"success": False, "error": f"{r} is required"}

    existing = fetch_one("recruiters", {"email": data["email"]})
    if existing:
        return {"success": False, "error": "Email already registered"}

    record = {
        "name": data["name"],
        "email": data["email"],
        "password": hash_password(data["password"]),
        "company": data.get("company", "")
    }

    new_id = insert("recruiters", record)

    log_event(new_id, "recruiter", "register", metadata={"email": data["email"]})

    return {"success": True, "recruiter_id": new_id}


# ------------------------------------------------------------
# Login (both seeker + recruiter)
# ------------------------------------------------------------
def login(email: str, password: str) -> dict | None:
    """
    Return:
        {
            "user_type": "seeker" | "recruiter",
            "user": user_record
        }
    Or None if invalid login.
    """
    logger.info("Login attempt email=%s", email)

    seeker = fetch_one("job_seekers", {"email": email})
    if seeker and verify_password(password, seeker["password"]):
        log_event(seeker["id"], "seeker", "login")
        return {"user_type": "seeker", "user": seeker}

    recruiter = fetch_one("recruiters", {"email": email})
    if recruiter and verify_password(password, recruiter["password"]):
        log_event(recruiter["id"], "recruiter", "login")
        return {"user_type": "recruiter", "user": recruiter}

    logger.info("Login failed for email=%s", email)
    return None
