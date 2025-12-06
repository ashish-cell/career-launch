import logging
from datetime import datetime

from services.storage_backend import insert, fetch_one, fetch_many, update
from services.activity_log_service import log_event

logger = logging.getLogger(__name__)


# ------------------------------------------------------------
# Submit application
# ------------------------------------------------------------
def submit_application(application_data: dict) -> dict:
    """
    Create a new application.

    Business rule:
        - A seeker may only apply to a job ONCE.
    Required fields:
        job_id, seeker_id
    """

    logger.info(
        "submit_application() job_id=%s seeker_id=%s",
        application_data.get("job_id"),
        application_data.get("seeker_id")
    )

    required = ["job_id", "seeker_id"]
    for r in required:
        if not application_data.get(r):
            return {"success": False, "error": f"{r} is required"}

    job_id = application_data["job_id"]
    seeker_id = application_data["seeker_id"]

    # Check if the seeker already applied
    existing = fetch_many("applications", where={"job_id": job_id, "seeker_id": seeker_id})
    if existing:
        return {"success": False, "error": "You have already applied to this job"}

    record = {
        "job_id": job_id,
        "seeker_id": seeker_id,
        "note": application_data.get("note", ""),
        "resume_filename": application_data.get("resume_filename", ""),
        "applied_at": datetime.utcnow().isoformat(),
        "status": "submitted"
    }

    new_id = insert("applications", record)

    # Log the action
    log_event(
        user_id=seeker_id,
        user_type="seeker",
        action="apply",
        metadata={"job_id": job_id}
    )

    return {"success": True, "application_id": new_id}


# ------------------------------------------------------------
# List applications for a job seeker
# ------------------------------------------------------------
def list_applications_for_seeker(seeker_id: int) -> list[dict]:
    logger.info("list_applications_for_seeker seeker_id=%s", seeker_id)

    apps = fetch_many(
        "applications",
        where={"seeker_id": seeker_id},
        order_by="applied_at",
        descending=True
    )

    return apps


# ------------------------------------------------------------
# List applicants for a specific job
# ------------------------------------------------------------
def list_applicants_for_job(job_id: int) -> list[dict]:
    """
    Recruiter's view: for each applicant, join with seeker info.
    """

    logger.info("list_applicants_for_job job_id=%s", job_id)

    apps = fetch_many(
        "applications",
        where={"job_id": job_id},
        order_by="applied_at",
        descending=True
    )

    results = []
    for app in apps:
        seeker = fetch_one("job_seekers", {"id": app["seeker_id"]})

        results.append({
            "application_id": app["id"],
            "seeker_id": app["seeker_id"],
            "name": seeker["name"],
            "years_experience": seeker["years_experience"],
            "skills": seeker["skills"],
            "resume_text": seeker["resume_text"],
            "note": app["note"],
            "status": app["status"],
            "applied_at": app["applied_at"],
        })

    return results


# ------------------------------------------------------------
# Update applicant status (submitted → shortlisted/rejected/hired)
# ------------------------------------------------------------
def update_application_status(application_id: int, new_status: str) -> dict:
    logger.info(
        "update_application_status() application_id=%s status=%s",
        application_id,
        new_status
    )

    allowed = ["submitted", "shortlisted", "rejected", "hired"]
    if new_status not in allowed:
        return {"success": False, "error": "Invalid status"}

    app = fetch_one("applications", {"id": application_id})
    if not app:
        return {"success": False, "error": "Application not found"}

    update("applications", application_id, {"status": new_status})

    # Log recruiter action
    log_event(
        user_id=app["seeker_id"],    # The action affects this seeker
        user_type="recruiter",       # This is a recruiter action
        action="update_status",
        metadata={
            "application_id": application_id,
            "new_status": new_status
        }
    )

    return {"success": True}
