import re

def normalize_phone(phone_number):
    """
    Нормалізує номер телефону: залишає тільки цифри та '+', 
    додає код '+38', якщо його немає.
    """
    # 1. Видаляємо всі символи, крім цифр та знака '+'
    # [^\d+] означає "все, що НЕ є цифрою (\d) і НЕ є плюсом (+)"
    cleaned_number = re.sub(r'[^\d+]', '', phone_number.strip())
    
    # 2. Логіка додавання префікса +38
    if cleaned_number.startswith('+'):
        # Якщо вже починається з '+', перевіряємо чи це повний код
        # (Наприклад, якщо було +380..., воно так і залишиться)
        normalized = cleaned_number
    elif cleaned_number.startswith('380'):
        # Якщо починається з 380, просто додаємо '+'
        normalized = '+' + cleaned_number
    else:
        # В усіх інших випадках (наприклад, 050...) додаємо '+38'
        normalized = '+38' + cleaned_number
        
    return normalized

# Перевірка згідно з нашим прикладом:
raw_numbers = [
    "067\t123 4567",
    "(095) 234-5678\n",
    "+380 44 123 4567",
    "380501234567",
    "    +38(050)123-32-34",
    "     0503451234",
    "(050)8889900",
    "38050-111-22-22",
    "38050 111 22 11   ",
]

sanitized_numbers = [normalize_phone(num) for num in raw_numbers]
print("Нормалізовані номери телефонів для SMS-розсилки:")
print(sanitized_numbers)