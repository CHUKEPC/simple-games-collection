import random
import os

# ANSI цвета
BLUE = '\033[94m'
GREEN = '\033[92m'
ENDC = '\033[0m'
BOLD = '\033[1m'

def create_card():
    ranges = [range(1, 16), range(16, 31), range(31, 46), range(46, 61), range(61, 76)]
    card = []
    for r in ranges:
        column = random.sample(r, 5)
        card.append(column)
    card[2][2] = "X"
    return card

def display_card(card, marked_numbers, winning_coords=None):
    """Выводит карточку. winning_coords — список кортежей (col, row) для подсветки зеленым."""
    print("\n  B   I   N   G   O")
    print("-" * 21)
    for row in range(5):
        row_str = ""
        for col in range(5):
            val = card[col][row]
            is_marked = (val == "X" or val in marked_numbers)

            # Проверяем, входит ли клетка в выигрышную линию
            is_winning = winning_coords and (col, row) in winning_coords

            display_val = "X" if val == "X" else str(val)

            if is_winning:
                row_str += f"|{GREEN}{BOLD}{display_val:>3}{ENDC}"
            elif is_marked:
                row_str += f"|{BLUE}{display_val:>3}{ENDC}"
            else:
                row_str += f"|{display_val:>3}"
        print(row_str + "|")
    print("-" * 21)

def get_winning_line(card, marked_numbers):
    """Проверяет победу и возвращает координаты выигрышной линии."""
    m = [[(card[c][r] == "X" or card[c][r] in marked_numbers) for r in range(5)] for c in range(5)]

    # Проверка столбцов
    for c in range(5):
        if all(m[c]):
            return [(c, r) for r in range(5)]

    # Проверка строк
    for r in range(5):
        if all(m[c][r] for c in range(5)):
            return [(c, r) for c in range(5)]

    # Диагональ 1 (\)
    if all(m[i][i] for i in range(5)):
        return [(i, i) for i in range(5)]

    # Диагональ 2 (/)
    if all(m[i][4-i] for i in range(5)):
        return [(i, 4-i) for i in range(5)]

    return None

def play_bingo():
    card = create_card()
    marked_numbers = set()
    all_balls = list(range(1, 76))
    random.shuffle(all_balls)

    print(f"{BOLD}--- СИНЕЕ БИНГО ЗАПУЩЕНО ---{ENDC}")

    while all_balls:
        display_card(card, marked_numbers)
        cmd = input(f"Нажмите Enter (Осталось шаров: {len(all_balls)}) или 'q' для выхода: ")
        if cmd.lower() == 'q': break

        ball = all_balls.pop()
        print(f"\nВыпал номер: >>> {BOLD}{ball}{ENDC} <<<")

        found = False
        for col in card:
            if ball in col:
                marked_numbers.add(ball)
                found = True

        if found:
            print(f"{BLUE}Есть попадание!{ENDC}")

        winning_line = get_winning_line(card, marked_numbers)
        if winning_line:
            # Очистка консоли перед финальным показом
            display_card(card, marked_numbers, winning_coords=winning_line)
            print(f"\n{GREEN}{BOLD}БИНГО! Выигрышная линия подсвечена зеленым!{ENDC}")
            break

if __name__ == "__main__":
    # Команда для включения поддержки ANSI в Windows (на всякий случай)
    os.system('')
    play_bingo()