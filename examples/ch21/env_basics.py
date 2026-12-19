import os

print(os.environ.get("LEDGER_DEMO", "not set"))
print(os.environ.get("HOME") is not None)

try:
    os.environ["LEDGER_MISSING"]
except KeyError as error:
    print("KeyError:", error)
