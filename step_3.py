import json
class Agent:
    def __init__(self,name,codename,level):
        self.name = name
        self.level = level
        self.codename = codename
    def introduce(self):
        print(f"I am agent {self.codename} with level {self.level}")

with open("agents.json", "r", encoding="utf-8") as f:
    agent = json.load(f)
print(agent)
print(type(agent))
print(agent["level"])

a = Agent(agent["name"],agent["codename"],agent["level"])
a.introduce()