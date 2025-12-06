import logging
from datetime import datetime

from services.storage_backend import insert, fetch_one, fetch_many, update
from services.activity_log_service import log_event

logger = logging.getLogger(__name__)

# ------------------------------------------------------------
# Create Job Posting
# ------------------------------------------------------------
def create_job(job_data: dict) -> dict:
    required = ["recruiter_id", "title", "description"]
    for r in required:
        if not job_data.get(r):
            return {"success": False, "error": f"{r} is required"}

    record = {
        "recruiter_id": job_data["recruiter_id"],
        "title": job_data["title"],
        "description": job_data["description"],
        "skills_required": job_data.get("skills_required", ""),
        "location": job_data.get("location", ""),
        "salary_min": job_data.get("salary_min", None),
        "salary_max": job_data.get("salary_max", None),
        "job_type": job_data.get("job_type", ""),
        "posted_at": datetime.utcnow().isoformat(),
        "views_count": 0,
    }

    new_id = insert("jobs", record)

    log_event(
        user_id=job_data["recruiter_id"],
        user_type="recruiter",
        action="post_job",
        metadata={"job_id": new_id},
    )

    return {"success": True, "job_id": new_id}


# ------------------------------------------------------------
# List Jobs
# ------------------------------------------------------------
def list_jobs(filters: dict | None = None) -> list[dict]:
    all_jobs = fetch_many("jobs", order_by="posted_at", descending=True)

    if not filters:
        return all_jobs

    filtered = []
    for job in all_jobs:
        ok = True

        if filters.get("location") and job.get("location", "").lower() != filters["location"].lower():
            ok = False
        if filters.get("job_type") and job.get("job_type", "").lower() != filters["job_type"].lower():
            ok = False

        if filters.get("salary_min") is not None:
            if job["salary_max"] is not None and job["salary_max"] < filters["salary_min"]:
                ok = False

        if filters.get("salary_max") is not None:
            if job["salary_min"] is not None and job["salary_min"] > filters["salary_max"]:
                ok = False

        if ok:
            filtered.append(job)

    return filtered


# ------------------------------------------------------------
# Get Job
# ------------------------------------------------------------
def get_job(job_id: int) -> dict | None:
    return fetch_one("jobs", {"id": job_id})


# ------------------------------------------------------------
# Increment Views
# ------------------------------------------------------------
def increment_job_views(job_id: int):
    job = fetch_one("jobs", {"id": job_id})
    if not job:
        return

    new_count = (job["views_count"] or 0) + 1
    update("jobs", job_id, {"views_count": new_count})


# ------------------------------------------------------------
# Search Jobs (Rule-Based)
# ------------------------------------------------------------
def search_jobs(keyword: str, filters: dict | None = None) -> list[dict]:
    keyword = keyword.lower()
    all_jobs = fetch_many("jobs", order_by="posted_at", descending=True)

    matched = [
        job for job in all_jobs
        if keyword in job["title"].lower()
        or keyword in job["description"].lower()
    ]

    if not filters:
        return matched

    # apply filters same as list_jobs
    filtered = []
    for job in matched:
        ok = True

        if filters.get("location") and job["location"].lower() != filters["location"].lower():
            ok = False
        if filters.get("job_type") and job["job_type"].lower() != filters["job_type"].lower():
            ok = False

        if filters.get("salary_min") is not None:
            if job["salary_max"] is not None and job["salary_max"] < filters["salary_min"]:
                ok = False

        if filters.get("salary_max") is not None:
            if job["salary_min"] is not None and job["salary_min"] > filters["salary_max"]:
                ok = False

        if ok:
            filtered.append(job)

    return filtered
