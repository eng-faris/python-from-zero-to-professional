import json as js
import math
import sys
from math import sqrt as square_root

print(math.floor(2.7), square_root(16), js.dumps({"a": 1}))
print(math.__name__, type(math).__name__)
print(sys.version_info[:2])

names = []
for name in dir(math):
    if name.startswith("fl"):
        names.append(name)
print(names)
