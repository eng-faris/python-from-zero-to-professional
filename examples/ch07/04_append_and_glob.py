from pathlib import Path

file = Path("work/ch07/append_demo.txt")
file.parent.mkdir(parents=True, exist_ok=True)

file.write_text("first\n", encoding="utf-8")
with file.open("a", encoding="utf-8") as handle:
    handle.write("second\n")
print(file.read_text(encoding="utf-8").splitlines())

file.write_text("replaced\n", encoding="utf-8")
print(file.read_text(encoding="utf-8").splitlines())

names = []
for path in file.parent.glob("*.txt"):
    names.append(path.name)
print(sorted(names))
