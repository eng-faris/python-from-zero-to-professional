from pathlib import Path

p = Path("work") / "ch07" / "expenses.txt"
print(p)
print(p.name, p.suffix, p.stem)
print(p.parent)
print(p.with_suffix(".csv"))
print(Path("tools/capture.sh").exists())
print(Path("no/such/file.txt").exists())
