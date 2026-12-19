cents = [1250, 4999, 800, 12000, 300]
doubled = [c * 2 for c in cents]
big = [c for c in cents if c >= 1000]
labels = {c: f"{c // 100}.{c % 100:02d}" for c in cents}
lengths = {len(word) for word in ["aa", "bb", "ccc"]}
pairs = [(x, y) for x in range(3) for y in range(2)]

print(doubled)
print(big)
print(labels)
print(sorted(lengths))
print(pairs)
