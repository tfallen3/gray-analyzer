from typing import Tuple

hex_digits = set("0123456789ABCDEFabcdef")

def is_gray(hex_color: str) -> bool:
    _validate_hex_input(hex_color)

    r = hex_color[1:3]
    g = hex_color[3:5]
    b = hex_color[5:7]

    return r == g == b

def to_gray(hex_color: str) -> Tuple[int,int,int]:
    _validate_hex_input(hex_color)

    r_hex = hex_color[1:3]
    g_hex = hex_color[3:5]
    b_hex = hex_color[5:7]

    r_dec = int(r_hex,16)
    g_dec = int(g_hex,16)
    b_dec = int(b_hex,16)

    gray_value = (r_dec + g_dec + b_dec) // 3

    dr = gray_value - r_dec
    dg = gray_value - g_dec
    db = gray_value - b_dec
    
    return dr, dg, db

def _validate_hex_input(hex_color: str) -> None:
    if not isinstance(hex_color, str):
        raise ValueError("Входной аргумент должен быть строкой")
    if len(hex_color) != 7:
        raise ValueError("Длина строки должна быть 7 символов(#RRGGBB)")
    if hex_color[0] != '#':
        raise ValueError("строка должна начинаться с '#' ")
    
    for char in hex_color[1:]:
        if char not in hex_digits:
            raise ValueError(f"Недопустимый символ '{char}'. Числа должны быть шестнадцатеричном коде -> '{hex_digits}'")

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
            if user_input.lower() in ('quit', 'exit', 'выход','q','e','ex'):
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