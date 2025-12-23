import random

def start_game():
    print("------------------------------------------------")
    print("👋 Добро пожаловать в игру 'Угадай число'!")
    print("   Я загадал число от 1 до 100.")
    print("   Попробуй угадать его за наименьшее число попыток.")
    print("------------------------------------------------")

    # Компьютер загадывает число
    secret_number = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            # Запрашиваем ввод у пользователя
            user_input = input("Твоя догадка: ")

            # Пробуем преобразовать ввод в целое число
            guess = int(user_input)
            attempts += 1

            # Логика сравнения
            if guess < secret_number:
                print("🔼 Мое число больше.")
            elif guess > secret_number:
                print("🔽 Мое число меньше.")
            else:
                print(f"🎉 Поздравляю! Ты угадал число {secret_number}!")
                print(f"🏆 Количество попыток: {attempts}")
                break # Выход из цикла при победе

        except ValueError:
            # Если пользователь ввел не число
            print("❌ Ошибка: Пожалуйста, введи целое число.")

if __name__ == "__main__":
    start_game()