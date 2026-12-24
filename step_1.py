with open("agent_note.txt", "w", encoding="utf-8") as f:
    f.write("Агент Нова прибув до штабу/.\n")
with open("agent_note.txt", "a", encoding="utf-8") as f:
    f.write("Агент отримав завдання")

with open("agent_note.txt", "r", encoding="utf-8") as f:
    text = f.read()
print("---Записи з файлу---")
print(text)



