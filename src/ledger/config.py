"""Read Ledger's settings from environment variables."""

import logging
import os
from collections.abc import Mapping
from dataclasses import dataclass, field
from pathlib import Path


class ConfigError(ValueError):
    """Raised when a setting has an unusable value."""


@dataclass(frozen=True, slots=True)
class Settings:
    db_path: Path
    log_level: str
    api_token: str | None = field(default=None, repr=False)


def load_settings(environ: Mapping[str, str] | None = None) -> Settings:
    """Build Settings from environment variables, with safe defaults."""
    env = os.environ if environ is None else environ
    level = env.get("LEDGER_LOG_LEVEL", "WARNING").upper()
    if level not in logging.getLevelNamesMapping():
        raise ConfigError(f"LEDGER_LOG_LEVEL is not a log level: {level!r}")
    return Settings(
        db_path=Path(env.get("LEDGER_DB", "ledger.db")),
        log_level=level,
        api_token=env.get("LEDGER_API_TOKEN"),
    )
