"""Show how Settings behaves: frozen, hidden token, and bad values."""

import dataclasses

from ledger.config import ConfigError, load_settings

settings = load_settings({"LEDGER_API_TOKEN": "demo-token-not-real"})
print(settings)
print("token is set:", settings.api_token is not None)

try:
    settings.log_level = "DEBUG"
except dataclasses.FrozenInstanceError as error:
    print("FrozenInstanceError:", error)

for bad in ("LOUD", ""):
    try:
        load_settings({"LEDGER_LOG_LEVEL": bad})
    except ConfigError as error:
        print("ConfigError:", error)

lower = load_settings({"LEDGER_LOG_LEVEL": "debug"})
print("lower-case accepted:", lower.log_level)
