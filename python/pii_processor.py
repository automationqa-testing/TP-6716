import logging

logger = logging.getLogger(__name__)


def process_user(email: str, ssn: str, phone: str) -> dict:
    # Intentionally logs PII — semgrep-pii should detect and report these
    logger.info("Processing user: %s", email)
    logger.debug("SSN submitted: %s", ssn)
    logger.warning("Phone on file: %s", phone)
    return {"status": "processed"}


def send_notification(user_email: str, message: str) -> bool:
    logger.info("Sending notification to %s: %s", user_email, message)
    return True
