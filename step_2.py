import json
agent = {
    "name": "Оля",
    "codename": "Alpha",
    "level": 1,
}
with open("agents.json", "w", encoding="utf-8") as f:
    json.dump(agent, f, ensure_ascii=False, indent=4)
print("Agent saved")
