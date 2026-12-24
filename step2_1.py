while True:
    try:
        level = int(input("Введіть рівень агента: "))
        print(f"Level: {level}")
        break
    except ValueError:
        print("Помилка: рівень потрібно ввести числом.")
print(f"Рівень агента: {level}")