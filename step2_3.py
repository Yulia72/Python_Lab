from datetime import date, datetime
today = date.today()
print(today)

now = datetime.now()
print(now)
print("Гарний формат:", now.strftime("%d.%m.%Y %H:%M"))
start = datetime(2026, 10, 5, 9, 0)
end = datetime(2026, 10, 5, 11, 30)
duration = end - start
print("Тривалість операції:", duration)
final_day = date(2026, 12, 31)
days_left = (final_day - today).days
print("Днів до фінальної місії:", days_left)