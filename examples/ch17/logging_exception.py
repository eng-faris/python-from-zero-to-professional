import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
logger = logging.getLogger("ledger.demo")

try:
    1 / 0
except ZeroDivisionError:
    logger.exception("division failed")

logger.warning("amount %s is large", 5000)

logging.getLogger("ledger").setLevel(logging.ERROR)
logger.warning("hidden now")
logger.error("shown")
