import logging

logger = logging.getLogger(__name__)


def process_order(order_id: str, amount: float) -> dict:
    logger.info("Processing order %s", order_id)
    logger.debug("Order amount: %.2f", amount)
    return {"order_id": order_id, "status": "processed"}


def cancel_order(order_id: str) -> bool:
    logger.info("Cancelling order %s", order_id)
    return True