from typing import Tuple

hex_digits = set('0123456789ABCDEFabcdef')

def is_gray(hex_color: str) -> bool:
    """
    Определяет, является ли цвет серым.
    
    Серым считается цвет, у которого все три компоненты (R, G, B) равны.
    """
    _validate_hex_input(hex_color)
    
    # Извлекаем компоненты цвета
    r = hex_color[1:3]
    g = hex_color[3:5]
    b = hex_color[5:7]
    
    # Проверяем, что все компоненты равны
    return r == g == b


def to_gray(hex_color: str) -> Tuple[int, int, int]:
    """
    Вычисляет значения, которые нужно прибавить к каждой составляющей цвета,
    чтобы он стал серым.
    """
    _validate_hex_input(hex_color)
    
    # Преобразуем шестнадцатеричные значения в десятичные
    r_hex = hex_color[1:3]
    g_hex = hex_color[3:5]
    b_hex = hex_color[5:7]
    
    r_dec = int(r_hex, 16)
    g_dec = int(g_hex, 16)
    b_dec = int(b_hex, 16)
    
    # Вычисляем среднее значение для серого цвета
    gray_value = (r_dec + g_dec + b_dec) // 3
    
    # Вычисляем разницы для каждой компоненты
    dr = gray_value - r_dec
    dg = gray_value - g_dec
    db = gray_value - b_dec
    
    return dr, dg, db


def _validate_hex_input(hex_color: str) -> None:
    """
    Проверяет корректность входной строки с шестнадцатеричным кодом цвета.
    """
    if not isinstance(hex_color, str):
        raise ValueError("Входной аргумент должен быть строкой")
    
    if len(hex_color) != 7:
        raise ValueError("Длина строки должна быть 7 символов (включая #)")
    
    if hex_color[0] != '#':
        raise ValueError("Строка должна начинаться с символа '#'")
    
    # Проверяем, что остальные символы являются допустимыми шестнадцатеричными цифрами
    for char in hex_color[1:]:
        if char not in hex_digits:
            raise ValueError(f"Недопустимый символ '{char}' в шестнадцатеричном коде")


def main():
    """
    Основная функция программы с циклическим запросом ввода от пользователя.
    """
    print("Программа для работы с оттенками серого")
    print("Формат ввода: #RRGGBB (например: #AABBCC)")
    print("Для выхода введите 'quit' или 'exit'")
    print("-" * 50)
    
    while True:
        try:
            user_input = input("\nВведите цвет в шестнадцатеричном формате: ").strip()
            
            # Проверяем команды выхода
            if user_input.lower() in ('quit', 'exit', 'выход'):
                print("Завершение работы программы.")
                break
            
            # Пропускаем пустые строки
            if not user_input:
                continue
            
            # Проверяем и анализируем цвет
            if is_gray(user_input):
                print(f"Цвет {user_input} ЯВЛЯЕТСЯ серым")
            else:
                print(f"Цвет {user_input} НЕ является серым")
                dr, dg, db = to_gray(user_input)
                print(f"Чтобы сделать цвет серым, нужно прибавить:")
                print(f"  К красной составляющей: {dr}")
                print(f"  К зеленой составляющей: {dg}") 
                print(f"  К синей составляющей: {db}")
                
        except ValueError as e:
            print(f"Ошибка ввода: {e}")
            print("Пожалуйста, используйте формат: #RRGGBB")
            print("где RR, GG, BB - шестнадцатеричные числа (0-9, A-F)")
        except KeyboardInterrupt:
            print("\n\nПрограмма прервана пользователем.")
            break
        except Exception as e:
            print(f"Неожиданная ошибка: {e}")


if __name__ == "__main__":
    main()