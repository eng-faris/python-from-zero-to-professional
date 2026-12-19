from pathlib import Path

import pytest

from ledger.config import ConfigError, load_settings


def test_defaults() -> None:
    settings = load_settings({})
    assert settings.db_path == Path("ledger.db")
    assert settings.log_level == "WARNING"
    assert settings.api_token is None


def test_values_come_from_the_environment() -> None:
    settings = load_settings({"LEDGER_DB": "x.db", "LEDGER_LOG_LEVEL": "info"})
    assert settings.db_path == Path("x.db")
    assert settings.log_level == "INFO"


def test_bad_log_level() -> None:
    with pytest.raises(ConfigError):
        load_settings({"LEDGER_LOG_LEVEL": "loud"})


def test_token_is_not_in_repr() -> None:
    settings = load_settings({"LEDGER_API_TOKEN": "s3cret-value"})
    assert settings.api_token == "s3cret-value"
    assert "s3cret-value" not in repr(settings)
