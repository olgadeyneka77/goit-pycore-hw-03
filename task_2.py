import random

def get_numbers_ticket(min_val, max_val, quantity):
    """
    Генеруємо набір унікальних відсортованих випадкових чисел для лотереї.
    
    Параметри:
    min_val (int): Мінімальне число (>= 1)
    max_val (int): Максимальне число (<= 1000)
    quantity (int): Кількість чисел для вибору
    
    Повертає:
    list: Відсортований список унікальних чисел або пустий список при невалідних даних.
    """
    
    # 1. Валідація вхідних даних згідно з вимогами
    if not (1 <= min_val <= quantity <= max_val <= 1000):
        return []
    
    # 2. Генерація унікальних чисел
    # range(min_val, max_val + 1) створює діапазон чисел від min до max включно
    # random.sample гарантує унікальність і вибирає потрібну кількість елементів
    try:
        numbers = random.sample(range(min_val, max_val + 1), quantity)
        
        # 3. Повертаємо відсортований список
        return sorted(numbers)
    
    except ValueError:
        # Додатковий захист, якщо раптом логіка валідації буде порушена
        return []

# Приклад використання:
lottery_numbers = get_numbers_ticket(1, 49, 6)
print("Ваші лотерейні числа:", lottery_numbers)

# Перевірка на невалідні дані:
print("Невалідні дані (порожньо):", get_numbers_ticket(10, 5, 6))