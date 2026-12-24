from datetime import date, datetime
FILENAME = "mission_journal.txt"
DATE_FORMAT = "%Y-%m-%d"
def ask_difficulty():
    while True:
        try:
            difficulty = int(input("Складність місії (1-5): "))
            return difficulty
        except ValueError:
            print("Помилка: складність потрібно ввести числом.")
def show_journal():
    print("=== ЖУРНАЛ МІСІЙ ===")
    try:
        with open(FILENAME, "r", encoding="utf-8") as file:
            print(file.read())
    except FileNotFoundError:
        print("Журнал порожній: жодної місії ще не записано.")


name = input("Назва нової місії: ")
difficulty = ask_difficulty()

start = datetime.now()
print("Місію розпочато:", start.strftime(DATE_FORMAT))

input("Натисніть Enter, коли місію буде виконано...")

end = datetime.now()
duration = end - start
seconds = int(duration.total_seconds())
print(f"Тривалість операції: {seconds} с")
with open(FILENAME, "a", encoding="utf-8") as file:
    file.write(f"{name} | складність: {difficulty} | початок: {start.strftime(DATE_FORMAT)} | "
               f"кінець: {end.strftime(DATE_FORMAT)} | тривалість: {seconds} с\n")

print("Запис додано до журналу.")
show_journal()