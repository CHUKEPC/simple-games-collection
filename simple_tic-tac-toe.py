import random

def print_board(board):
    for i in range(3):
        print(f" {board[i*3]} | {board[i*3+1]} | {board[i*3+2]} ")
        if i < 2:
            print("---+---+---")

def check_win(board):
    win_coords = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]
    for coord in win_coords:
        if board[coord[0]] == board[coord[1]] == board[coord[2]] != " ":
            return board[coord[0]]
    return None

def get_computer_move(board):
    win_coords = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]

    # 1. Проверка: может ли бот (O) выиграть сейчас?
    for a, b, c in win_coords:
        line = [board[a], board[b], board[c]]
        if line.count("O") == 2 and line.count(" ") == 1:
            indices = [a, b, c]
            return indices[line.index(" ")]

    # 2. Проверка: нужно ли блокировать игрока (X)?
    for a, b, c in win_coords:
        line = [board[a], board[b], board[c]]
        if line.count("X") == 2 and line.count(" ") == 1:
            indices = [a, b, c]
            return indices[line.index(" ")]

    # 3. Стратегия: занять центр, если он свободен
    if board[4] == " ":
        return 4

    # 4. Если ничего не подошло — случайный ход
    free_cells = [i for i, cell in enumerate(board) if cell == " "]
    return random.choice(free_cells)

def main():
    board = [" "] * 9
    current_player = "X"

    print("--- КРЕСТИКИ-НОЛИКИ ---")
    print("1. Играть против друга")
    print("2. Играть против компьютера")

    mode = input("Выберите режим (1/2): ")
    is_vs_computer = (mode == "2")

    for turn in range(9):
        print_board(board)

        if current_player == "X" or not is_vs_computer:
            # Ход человека
            while True:
                try:
                    move = int(input(f"Игрок {current_player}, ваш ход (1-9): ")) - 1
                    if 0 <= move <= 8 and board[move] == " ":
                        board[move] = current_player
                        break
                    else:
                        print("Ошибка: клетка занята или не существует.")
                except ValueError:
                    print("Введите число!")
        else:
            # Ход компьютера
            print("Ход компьютера...")
            move = get_computer_move(board)
            board[move] = "O"

        winner = check_win(board)
        if winner:
            print_board(board)
            print(f"Конец игры! Победил: {winner}")
            return

        current_player = "O" if current_player == "X" else "X"

    print_board(board)
    print("Ничья!")

if __name__ == "__main__":
    main()