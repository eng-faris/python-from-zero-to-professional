import json

data = {"category": "food", "cents": 1250, "note": "café", "tags": ["lunch", "work"]}
text = json.dumps(data)
print(text)
print(json.dumps(data, ensure_ascii=False, indent=2))
print(json.loads(text) == data)
print(type(json.loads("[1, 2]")), json.loads("null"), json.loads("true"))

try:
    json.loads("{'category': 'food'}")
except json.JSONDecodeError as error:
    print("JSONDecodeError:", error)
