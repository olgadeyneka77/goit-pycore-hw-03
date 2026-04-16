from datetime import datetime

def get_days_from_today(date):
    """
    Розраховує кількість днів між заданою датою (РРРР-ММ-ДД) і сьогоднішнім днем.
    
    Повертає:
    int: Кількість днів (позитивне число, якщо дата в минулому, 
         від'ємне — якщо в майбутньому).
    """
    try:
        # 1. Перетворюємо рядок у об'єкт datetime
        given_date = datetime.strptime(date, '%Y-%m-%d').date()
        
        # 2. Отримуємо поточну дату (тільки дату, без часу)
        today = datetime.today().date()
        
        # 3. Розраховуємо різницю
        # Результатом віднімання дат є об'єкт timedelta
        delta = today - given_date
        
        # 4. Повертаємо кількість днів як ціле число
        return delta.days
        
    except ValueError:
        # Якщо формат дати неправильний
        return "Помилка: Неправильний формат дати. Використовуйте 'РРРР-ММ-ДД'."
    except Exception as e:
        #  Будь-які інші помилки
        return f"Виникла помилка: {e}"

# Приклад використання:
print(get_days_from_today("2021-10-09"))
print(get_days_from_today("2026-04-01"))  # Минула дата відносно сьогодні (16 квітня 2026)
