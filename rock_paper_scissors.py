import random

def play_game():
    # Словарь для расшифровки сокращений
    mapping = {
        "к": "камень",
        "н": "ножницы",
        "б": "бумага"
    }

    print("--- Игра 'Камень, ножницы, бумага' (сокращенная версия) ---")
    print("Управление: к - камень, н - ножницы, б - бумага, выход - завершить")

    while True:
        user_input = input("\nВаш ход (к/н/б): ").lower()

        if user_input == 'выход':
            print("Игра окончена. Пока!")
            break

        if user_input not in mapping:
            print("Неверный ввод! Используйте только 'к', 'н' или 'б'.")
            continue

        # Получаем полное название выбора игрока
        user_choice = mapping[user_input]

        # Компьютер выбирает из ключей словаря ('к', 'н', 'б')
        computer_input = random.choice(list(mapping.keys()))
        computer_choice = mapping[computer_input]

        print(f"Вы выбрали: {user_choice}")
        print(f"Компьютер выбрал: {computer_choice}")

        # Логика определения победителя
        if user_input == computer_input:
            print("Ничья!")
        elif (user_input == "к" and computer_input == "н") or \
             (user_input == "н" and computer_input == "б") or \
             (user_input == "б" and computer_input == "к"):
            print("Вы победили! 🎉")
        else:
            print("Вы проиграли! 🤖")

if __name__ == "__main__":
    play_game()