import logging

logger = logging.getLogger(__name__)


def adjust_stock(sku: str, delta: int) -> int:
    logger.info("Adjusting stock for %s by %d", sku, delta)
    return delta


def stock_level(sku: str) -> int:
    logger.debug("Reading stock level for %s", sku)
    return 0