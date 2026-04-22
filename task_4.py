from datetime import datetime, timedelta

def get_upcoming_birthdays(users):
    # Отримуємо поточну дату (тільки дату без часу)
    today = datetime.today().date()
 
    upcoming_birthdays = []

    for user in users:
        # Перетворюємо рядок дати народження в об'єкт date
        # Оскільки вхідний формат 'рік.місяць.дата', використовуємо "%Y.%m.%d"
        birthday = datetime.strptime(user["birthday"], "%Y.%m.%d").date()
        
        # Визначаємо день народження в поточному році
        birthday_this_year = birthday.replace(year=today.year)

        # Якщо день народження вже минув у цьому році, переносимо на наступний
        if birthday_this_year < today:
            birthday_this_year = birthday_this_year.replace(year=today.year + 1)

        # Рахуємо різницю в днях між сьогодні і днем народження
        days_until_birthday = (birthday_this_year - today).days

        # Перевіряємо, чи день народження в межах наступних 7 днів (включаючи сьогодні)
        if 0 <= days_until_birthday <= 7:
            congratulation_date = birthday_this_year

            # Перевіряємо, чи не припадає дата на вихідні
            # weekday() повертає 0 для понеділка, 5 для суботи, 6 для неділі
            day_of_week = congratulation_date.weekday()
            
            if day_of_week == 5:  # Субота
                # Переносимо на 2 дні вперед (понеділок)
                congratulation_date += timedelta(days=2)
            elif day_of_week == 6:  # Неділя
                # Переносимо на 1 день вперед (понеділок)
                congratulation_date += timedelta(days=1)

            # Додаємо дані у список у потрібному форматі рядка
            upcoming_birthdays.append({
                "name": user["name"],
                "congratulation_date": congratulation_date.strftime("%Y.%m.%d")
            })

    return upcoming_birthdays

# Приклад використання:
users = [
    {"name": "Kurulo Khamov", "birthday": "1985.04.23"}, # Наприклад, якщо сьогодні 21.04
    {"name": "Natali Shulyak", "birthday": "1990.04.24"}, 
    {"name": "Oleh Andrus", "birthday": "1992.04.26"},  # Випадає на неділю
    {"name": "Svitlana Shevchenko", "birthday": "1977.05.07"}
]

print("Список привітань на цьому тижні:", get_upcoming_birthdays(users))