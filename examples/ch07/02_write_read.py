from pathlib import Path

folder = Path("work/ch07")
folder.mkdir(parents=True, exist_ok=True)
file = folder / "expenses.txt"

lines = ["2026-12-01,food,1250", "2026-12-02,rent,80000", "2026-12-03,café,450"]
file.write_text("\n".join(lines) + "\n", encoding="utf-8")

text = file.read_text(encoding="utf-8")
print(text, end="")
print(file.stat().st_size, "bytes")
print(len(text), "characters")
