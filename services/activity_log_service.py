import logging
from datetime import datetime
from .storage_backend import insert

logger = logging.getLogger(__name__)

def log_event(user_id: int, user_type: str, action: str, metadata: dict | None = None):
    """
    Create an activity log entry.

    Fields (from PRD):
        - user_id        (int)
        - user_type      ("seeker" or "recruiter")
        - action         ("search", "view_job", "apply", ...)
        - metadata       (text or JSON string)
        - timestamp      (ISO formatted)
    """

    if metadata is None:
        metadata = {}

    entry = {
        "user_id": user_id,
        "user_type": user_type,
        "action": action,
        "metadata": str(metadata),      # v0.9 uses simple text, not JSON serialization
        "timestamp": datetime.utcnow().isoformat()
    }

    logger.info(
        "Logging event: user_id=%s user_type=%s action=%s",
        user_id, user_type, action
    )

    return insert("activity_log", entry)
