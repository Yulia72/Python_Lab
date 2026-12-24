# Python Lab · Урок 7 — фінальна програма уроку
# Архів агентства: зберігаємо список агентів у JSON-файл і завантажуємо його назад

import json

FILENAME = "agents.json"

class Agent:
    def __init__(self, name, codename, level):
        self.name = name
        self.codename = codename
        self.level = level

    def __str__(self):
        return f"Агент {self.codename} | ім'я: {self.name} | рівень: {self.level}"

    def to_dict(self):
        return {"name": self.name, "codename": self.codename, "level": self.level}


def save_agents(agents):
    data = []
    for agent in agents:
        data.append(agent.to_dict())
    with open(FILENAME, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)
    print(f"Збережено агентів: {len(data)}")


def load_agents():
    with open(FILENAME, "r", encoding="utf-8") as file:
        data = json.load(file)
    agents = []
    for item in data:
        agents.append(Agent(item["name"], item["codename"], item["level"]))
    return agents


team = [
    Agent("Оля", "NOVA", 2),
    Agent("Макс", "BYTE", 3),
    Agent("Іра", "ECHO", 2),
]

#save_agents(team)

archive = load_agents()
print("=== АРХІВ АГЕНТСТВА ===")
for agent in archive:
    print(agent)
