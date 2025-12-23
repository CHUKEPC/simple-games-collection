import random
import time

def start_game():
    print("=== ИГРА: БЫСТРЫЙ СЧЕТ ===")
    print("У тебя есть 5 секунд на каждый пример. С каждым раундом числа растут!")
    print("Нажми Enter, чтобы начать...")
    input()

    score = 0
    level = 1

    while True:
        # Усложнение: диапазон чисел растет вместе с уровнем
        num1 = random.randint(1, 5 * level)
        num2 = random.randint(1, 5 * level)
        operation = random.choice(['+', '-'])

        # Вычисляем правильный ответ
        if operation == '+':
            correct_answer = num1 + num2
        else:
            # Чтобы не было отрицательных чисел для новичков
            if num1 < num2: num1, num2 = num2, num1
            correct_answer = num1 - num2

        print(f"\nРаунд {level} | Счет: {score}")
        print(f"Пример: {num1} {operation} {num2} = ?")

        start_time = time.time()

        try:
            # Ожидаем ввод пользователя
            user_input = input("Ответ: ")
            end_time = time.time()

            # Проверка времени
            if end_time - start_time > 5:
                print(f"⌛ Слишком медленно! Время вышло. Правильный ответ был: {correct_answer}")
                break

            # Проверка ответа
            if int(user_input) == correct_answer:
                print("✅ Верно!")
                score += 1
                level += 1 # Повышаем сложность
            else:
                print(f"❌ Ошибка! Правильный ответ: {correct_answer}")
                break

        except ValueError:
            print("Нужно вводить только числа!")
            break

    print("\n--- ИГРА ОКОНЧЕНА ---")
    print(f"Твой итоговый счет: {score}")
    print(f"Ты дошел до {level} уровня сложности.")

if __name__ == "__main__":
    start_game()