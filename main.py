# ==========================================
# Программа для работы с длинными числами
# Умножение Карацубы и деление столбиком
# ==========================================


def check_input(value):
    """Проверка корректности входных данных."""
    try:
        value_str = str(value).strip()
        
        if not value_str:
            raise ValueError("Введена пустая строка")
        
        # Проверяем на корректность числа (включая отрицательные)
        if value_str.startswith('-'):
            if not value_str[1:].isdigit():
                raise ValueError(f"Некорректное число: {value_str}")
        else:
            if not value_str.isdigit():
                raise ValueError(f"Некорректное число: {value_str}")
        
        return int(value_str)
        
    except ValueError as e:
        if "invalid literal" in str(e):
            raise ValueError(f"Введено не число: {value}")
        raise


def get_number(prompt):
    """Запрос числа у пользователя с проверкой ввода."""
    while True:
        try:
            user_input = input(prompt)
            number = check_input(user_input)
            return number
        except ValueError as e:
            print(f"Ошибка: {e}")
            print("Пожалуйста, попробуйте снова.\n")


def karatsuba(x, y):
    """
    Умножение Карацубы.
    Алгоритм 'разделяй и властвуй' для умножения больших чисел.
    """
    # Базовый случай: если числа маленькие, умножаем как обычно
    if x < 10 or y < 10:
        return x * y
    
    # Находим длину самого длинного числа
    n = max(len(str(abs(x))), len(str(abs(y))))
    m = n // 2  # Делим длину пополам
    
    # Разделяем числа на старшую и младшую части
    high1, low1 = divmod(x, 10**m)
    high2, low2 = divmod(y, 10**m)
    
    # Три рекурсивных умножения
    z0 = karatsuba(low1, low2)
    z1 = karatsuba(low1 + high1, low2 + high2)
    z2 = karatsuba(high1, high2)
    
    # Собираем результат по формуле Карацубы
    return (z2 * 10**(2*m)) + ((z1 - z2 - z0) * 10**m) + z0


def long_division(dividend, divisor):
    """
    Деление столбиком (алгоритм длинного деления).
    Возвращает кортеж (частное, остаток).
    """
    if divisor == 0:
        raise ValueError("Ошибка: деление на ноль невозможно!")
    
    # Работаем с модулями чисел
    abs_dividend = abs(dividend)
    abs_divisor = abs(divisor)
    
    dividend_str = str(abs_dividend)
    quotient_str = ""
    current = 0
    
    for digit in dividend_str:
        current = current * 10 + int(digit)
        
        q = 0
        while current >= abs_divisor:
            current -= abs_divisor
            q += 1
            
        quotient_str += str(q)
    
    quotient = int(quotient_str) if quotient_str else 0
    
    # Определяем знак частного
    if (dividend < 0) != (divisor < 0):
        quotient = -quotient
    
    return quotient, current


def print_separator():
    """Вывод разделителя."""
    print("\n" + "=" * 60 + "\n")


def main():
    """Главная функция программы."""
    print_separator()
    print("ПРОГРАММА ДЛЯ РАБОТЫ С ДЛИННЫМИ ЧИСЛАМИ")
    print("Умножение Карацубы и деление столбиком")
    print_separator()
    
    # Запрос первого числа с проверкой
    print("Введите первое число:")
    num1 = get_number("  Число A: ")
    
    # Запрос второго числа с проверкой
    print("\nВведите второе число:")
    num2 = get_number("  Число B: ")
    
    print_separator()
    print(f"Введены числа: A = {num1}, B = {num2}")
    print_separator()
    
    # Умножение Карацубы
    print("УМНОЖЕНИЕ КАРАЦУБЫ:")
    try:
        result_mult = karatsuba(num1, num2)
        print(f"  {num1} × {num2} = {result_mult}")
        
        # Проверка через обычное умножение Python
        check_mult = num1 * num2
        print(f"  Проверка (обычное умножение): {check_mult}")
        
        if result_mult == check_mult:
            print("  ✓ Результат верный!")
        else:
            print("  ✗ Ошибка в вычислениях!")
    except Exception as e:
        print(f"  Ошибка при умножении: {e}")
    
    print_separator()
    
    # Деление столбиком
    print("ДЕЛЕНИЕ СТОЛБИКОМ:")
    try:
        quotient, remainder = long_division(num1, num2)
        print(f"  {num1} ÷ {num2}")
        print(f"  Частное: {quotient}")
        print(f"  Остаток: {remainder}")
        
        # Проверка: частное * делитель + остаток = делимое
        check_div = quotient * num2 + remainder
        print(f"  Проверка: {quotient} × {num2} + {remainder} = {check_div}")
        
        if check_div == num1:
            print("  ✓ Результат верный!")
        else:
            print("  ✗ Ошибка в вычислениях!")
    except ValueError as e:
        print(f"  {e}")
    
    print_separator()
    print("Программа завершена.")


# Запуск программы
if __name__ == "__main__":
    main()