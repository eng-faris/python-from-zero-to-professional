import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
logger = logging.getLogger("ledger.demo")

logger.debug("this debug line is below the INFO level")
logger.info("loaded %d expenses", 3)
logger.warning("category %r is not known", "fun")

try:
    int("abc")
except ValueError:
    logger.exception("could not read an amount")
