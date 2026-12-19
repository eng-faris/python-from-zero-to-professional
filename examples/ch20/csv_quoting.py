import csv
import io

rows = [
    ["2026-12-01", "food", "1250", "lunch, with a friend"],
    ["2026-12-02", "rent", "80000", 'the "big" one'],
]

buffer = io.StringIO()
csv.writer(buffer, lineterminator="\n").writerows(rows)
print(buffer.getvalue(), end="")

buffer.seek(0)
for row in csv.reader(buffer):
    print(row)

print("naive split:", rows[0][3].split(","))
print(",".join(rows[0]).split(","))
