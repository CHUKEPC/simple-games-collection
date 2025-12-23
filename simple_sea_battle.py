import random
import os

# Цвета
GREEN = "\033[32m"
BLUE = "\033[34m"
RED = "\033[31m"
RESET = "\033[0m"

def create_board(size):
    return [["0"] * size for _ in range(size)]

def colorize(char):
    if char == "1": return f"{GREEN}■{RESET}"
    if char == "X": return f"{RED}X{RESET}"
    if char == "T": return f"{BLUE}T{RESET}"
    return "·"

def print_boards(player_board, bot_view, size):
    os.system('cls' if os.name == 'nt' else 'clear')

    print(f"\n  {'ВАШЕ ПОЛЕ':<15}        {'ПОЛЕ БОТА':<15}")

    header = "  " + " ".join(map(str, range(size)))
    print(f"{header}          {header}")

    for i in range(size):
        # Левая часть (игрок)
        p_cells = [colorize(cell) for cell in player_board[i]]
        p_row = f"{i} " + " ".join(p_cells)

        # Правая часть (бот)
        b_cells = [colorize(cell) for cell in bot_view[i]]
        b_row = f"{i} " + " ".join(b_cells)

        print(f"{p_row}          {b_row}")

    print("\n" + "-" * 45)

def place_ships(board, count, size):
    placed = 0
    while placed < count:
        x, y = random.randint(0, size-1), random.randint(0, size-1)
        if board[x][y] == "0":
            board[x][y] = "1"
            placed += 1

def game():
    SIZE = 6
    SHIPS = 4
    p_board = create_board(SIZE)
    b_board = create_board(SIZE)
    b_view = create_board(SIZE)

    place_ships(p_board, SHIPS, SIZE)
    place_ships(b_board, SHIPS, SIZE)

    p_lives, b_lives = SHIPS, SHIPS

    while p_lives > 0 and b_lives > 0:
        print_boards(p_board, b_view, SIZE)

        try:
            move = input("Ваш выстрел (ряд столбец): ").split()
            if not move: continue
            x, y = int(move[0]), int(move[1])

            if not (0 <= x < SIZE and 0 <= y < SIZE) or b_view[x][y] != "0":
                print("Неверные координаты или уже стреляли!")
                continue

            if b_board[x][y] == "1":
                b_view[x][y] = "X"
                b_board[x][y] = "X"
                b_lives -= 1
                if b_lives == 0: break
                continue # Дополнительный ход при попадании
            else:
                b_view[x][y] = "T"
        except (ValueError, IndexError):
            print("Введите два числа через пробел (например: 1 2)")
            continue

        # Ход бота
        while True:
            bx, by = random.randint(0, SIZE-1), random.randint(0, SIZE-1)
            if p_board[bx][by] in ["0", "1"]:
                if p_board[bx][by] == "1":
                    p_board[bx][by] = "X"
                    p_lives -= 1
                    if p_lives == 0: break
                    continue # Бот тоже ходит снова при попадании
                else:
                    p_board[bx][by] = "T"
                    break

    print_boards(p_board, b_view, SIZE)
    if b_lives == 0:
        print(f"\n{GREEN}ПОБЕДА! ВЫ ПОТОПИЛИ ВСЕ КОРАБЛИ!{RESET}")
    else:
        print(f"\n{RED}ПОРАЖЕНИЕ! ВАШ ФЛОТ УНИЧТОЖЕН.{RESET}")

if __name__ == "__main__":
    if os.name == 'nt':
        import ctypes
        kernel32 = ctypes.windll.kernel32
        kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)
    game()