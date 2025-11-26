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