import json
FILENAME = "agents.json"
try:
    with open(FILENAME, "r", encoding="utf-8") as file:
        agents = json.load(file)
    print(f"Downloaded {len(agents)} agents")
except FileNotFoundError:
    print("No agents found")
    agents = []
finally:
    print("Stopped")

try:
    report = "Рівень агента: " + 3
except TypeError:
    print("Помилка: не можна додати текст і число.")