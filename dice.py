import random
import time

def play_dice():
    print("--- Добро пожаловать в игру в кости! ---")

    while True:
        input("\nНажмите Enter, чтобы бросить кубики...")

        # Имитация броска игрока
        user_score = random.randint(1, 6)
        print(f"Вы выбросили: {user_score}")

        print("Компьютер бросает кости...")
        time.sleep(1)  # Небольшая пауза для эффекта ожидания

        # Имитация броска компьютера
        cpu_score = random.randint(1, 6)
        print(f"Компьютер выбросил: {cpu_score}")

        # Определение победителя
        if user_score > cpu_score:
            print("🎉 Вы победили!")
        elif user_score < cpu_score:
            print("💻 Победил компьютер.")
        else:
            print("🤝 Ничья!")

        # Предложение сыграть еще раз
        again = input("\nХотите сыграть еще раз? (да/нет): ").lower()
        if again != 'да':
            print("Спасибо за игру! До свидания.")
            break

if __name__ == "__main__":
    play_dice()