import logging
from services.storage_backend import fetch_one, update

logger = logging.getLogger(__name__)


# ------------------------------------------------------------
# Job Seeker Get / Update
# ------------------------------------------------------------
def get_job_seeker(seeker_id: int) -> dict | None:
    logger.info("get_job_seeker() seeker_id=%s", seeker_id)
    return fetch_one("job_seekers", {"id": seeker_id})


def update_job_seeker(seeker_id: int, updates: dict) -> dict | None:
    """
    Updates allowed:
        - name
        - location
        - years_experience
        - skills
        - resume_text

    No password updates here.
    """
    logger.info("update_job_seeker() seeker_id=%s updates=%s", seeker_id, updates)

    # Make sure user exists
    user = fetch_one("job_seekers", {"id": seeker_id})
    if not user:
        return None

    update("job_seekers", seeker_id, updates)

    # Return updated user
    return fetch_one("job_seekers", {"id": seeker_id})


# ------------------------------------------------------------
# Recruiter Get / Update
# ------------------------------------------------------------
def get_recruiter(recruiter_id: int) -> dict | None:
    logger.info("get_recruiter() recruiter_id=%s", recruiter_id)
    return fetch_one("recruiters", {"id": recruiter_id})


def update_recruiter(recruiter_id: int, updates: dict) -> dict | None:
    """
    Updates allowed:
        - name
        - company
    """

    logger.info("update_recruiter() recruiter_id=%s updates=%s", recruiter_id, updates)

    user = fetch_one("recruiters", {"id": recruiter_id})
    if not user:
        return None

    update("recruiters", recruiter_id, updates)

    return fetch_one("recruiters", {"id": recruiter_id})
