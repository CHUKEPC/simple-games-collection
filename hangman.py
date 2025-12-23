import random

def get_hangman_stages():
    """Возвращает список этапов отрисовки виселицы."""
    return [
        # 0 жизней: проигрыш
        """
           --------
           |      |
           |      O
           |     \\|/
           |      |
           |     / \\
           -
        """,
        # 1 жизнь
        """
           --------
           |      |
           |      O
           |     \\|/
           |      |
           |     /
           -
        """,
        # 2 жизни
        """
           --------
           |      |
           |      O
           |     \\|/
           |      |
           |
           -
        """,
        # 3 жизни
        """
           --------
           |      |
           |      O
           |     \\|
           |      |
           |
           -
        """,
        # 4 жизни
        """
           --------
           |      |
           |      O
           |      |
           |      |
           |
           -
        """,
        # 5 жизней
        """
           --------
           |      |
           |      O
           |
           |
           |
           -
        """,
        # 6 жизней: начало игры
        """
           --------
           |      |
           |
           |
           |
           |
           -
        """
    ]

def get_word():
    """Выбирает случайное слово из списка."""
    words = [
        'РАЗРАБОТКА', 'ПИТОН', 'АЛГОРИТМ', 'КЛАВИАТУРА',
        'МОНИТОР', 'ИНТЕРНЕТ', 'ПРОГРАММА', 'СЕРВЕР',
        'ДАННЫЕ', 'ФУНКЦИЯ', 'ПЕРЕМЕННАЯ', 'ЦИКЛ'
    ]
    return random.choice(words).upper()

def play():
    """Основная логика игры."""
    word = get_word()
    word_completion = "_" * len(word)  # Строка с прочерками, например "_____"
    guessed = False                    # Флаг победы
    guessed_letters = []               # Список уже названных букв
    guessed_words = []                 # Список уже названных слов (если игрок рискнет)
    tries = 6                          # Количество попыток
    stages = get_hangman_stages()      # Загружаем графику

    print("Давай играть в Виселицу!")
    print(stages[tries])
    print(word_completion)
    print("\n")

    while not guessed and tries > 0:
        guess = input("Введите букву или слово целиком: ").upper()

        # Проверка ввода одной буквы
        if len(guess) == 1 and guess.isalpha():
            if guess in guessed_letters:
                print("Вы уже называли эту букву:", guess)
            elif guess not in word:
                print(f"Буквы {guess} нет в слове.")
                tries -= 1
                guessed_letters.append(guess)
            else:
                print(f"Отлично! Буква {guess} есть в слове!")
                guessed_letters.append(guess)

                # Обновляем строку с открытыми буквами
                word_as_list = list(word_completion)
                indices = [i for i, letter in enumerate(word) if letter == guess]
                for index in indices:
                    word_as_list[index] = guess
                word_completion = "".join(word_as_list)

                if "_" not in word_completion:
                    guessed = True

        # Проверка ввода слова целиком
        elif len(guess) == len(word) and guess.isalpha():
            if guess in guessed_words:
                print("Вы уже называли это слово:", guess)
            elif guess != word:
                print(f"Слово {guess} неверное.")
                tries -= 1
                guessed_words.append(guess)
            else:
                guessed = True
                word_completion = word

        # Некорректный ввод
        else:
            print("Некорректный ввод. Пожалуйста, введите букву или слово.")

        # Вывод текущего состояния после хода
        print(stages[tries])
        print(word_completion)
        print("\n")

    # Итог игры
    if guessed:
        print("Поздравляю! Вы угадали слово! Вы победили!")
    else:
        print(f"Вы проиграли. Загаданное слово было: {word}.")

def main():
    """Запуск игры и предложение сыграть снова."""
    while True:
        play()
        if input("Хотите сыграть еще раз? (Д/Н): ").upper() != 'Д':
            print("Спасибо за игру! До встречи.")
            break

if __name__ == "__main__":
    main()