import logging

from config.logger import setup_logger


def test_setup_logger_uses_debug_for_development() -> None:
    setup_logger("development")

    assert logging.getLogger().level == logging.DEBUG


def test_setup_logger_uses_critical_for_production() -> None:
    setup_logger("production")

    assert logging.getLogger().level == logging.CRITICAL


def test_setup_logger_defaults_to_critical() -> None:
    setup_logger(None)

    assert logging.getLogger().level == logging.CRITICAL
