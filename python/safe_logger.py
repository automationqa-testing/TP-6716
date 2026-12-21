import logging

logger = logging.getLogger(__name__)


def process_order(order_id: str, amount: float) -> dict:
    # Logs only non-PII data — semgrep-pii should not flag these
    logger.info("Processing order %s", order_id)
    logger.debug("Order amount: %.2f", amount)
    return {"order_id": order_id, "status": "ok"}


def cache_result(key: str, value: object) -> None:
    logger.info("Caching result for key %s", key)
