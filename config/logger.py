import logging

from config.env import ENV


def setup_logger(environment: str | None = ENV) -> None:
    normalized_environment = (environment or "").strip().lower()
    log_level = (
        logging.DEBUG
        if normalized_environment == "development"
        else logging.CRITICAL
    )

    logging.basicConfig(
        level=log_level,
        format="%(asctime)s %(levelname)s [%(name)s] %(message)s",
        force=True,
    )
