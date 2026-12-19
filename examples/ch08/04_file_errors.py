from pathlib import Path

try:
    Path("work/ch08/missing.txt").read_text(encoding="utf-8")
except FileNotFoundError as error:
    print("Caught:", type(error).__name__)
    print("Message:", error)
