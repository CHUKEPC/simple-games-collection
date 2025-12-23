import os
import random
import time
import copy

def create_board():
    # 'w', 'b' - обычные, 'W', 'B' - дамки
    board = [[' ' for _ in range(8)] for _ in range(8)]
    for r in range(3):
        for c in range(8):
            if (r + c) % 2 != 0: board[r][c] = 'b'
    for r in range(5, 8):
        for c in range(8):
            if (r + c) % 2 != 0: board[r][c] = 'w'
    return board

def print_board(board):
    os.system('cls' if os.name == 'nt' else 'clear')
    print("\n   0 1 2 3 4 5 6 7")
    print("  -----------------")
    for r in range(8):
        row_str = f"{r} |"
        for c in range(8):
            char = board[r][c]
            # Визуально выделяем дамки
            display_char = char.upper() if char in ['w', 'b', 'W', 'B'] else ' '
            if char == 'W': display_char = '♔'
            if char == 'B': display_char = '♚'
            row_str += char + "|"
        print(row_str)
        print("  -----------------")

def check_move_validity(board, start, end, player):
    sr, sc = start
    er, ec = end
    if not (0 <= er < 8 and 0 <= ec < 8): return False
    if board[er][ec] != ' ': return False

    piece = board[sr][sc]
    if piece.lower() != player.lower(): return False

    dr, dc = er - sr, ec - sc
    dist_r, dist_c = abs(dr), abs(dc)

    # Логика обычной шашки
    if piece in ['w', 'b']:
        # Обычный ход
        if dist_r == 1 and dist_c == 1:
            if (piece == 'w' and dr == -1) or (piece == 'b' and dr == 1):
                return True
        # Взятие
        if dist_r == 2 and dist_c == 2:
            mr, mc = (sr + er) // 2, (sc + ec) // 2
            opponent = 'b' if player == 'w' else 'w'
            if board[mr][mc].lower() == opponent:
                return True

    # Логика дамки (упрощенная: ходит на любую дистанцию по диагонали)
    else:
        if dist_r == dist_c:
            step_r = 1 if dr > 0 else -1
            step_c = 1 if dc > 0 else -1
            curr_r, curr_c = sr + step_r, sc + step_c
            skipped = 0
            while curr_r != er:
                if board[curr_r][curr_c].lower() == player.lower(): return False
                if board[curr_r][curr_c] != ' ':
                    skipped += 1
                curr_r += step_r
                curr_c += step_c
            return skipped <= 1 # Дамка может прыгнуть через 1 фигуру

    return False

def get_valid_moves(board, player):
    moves = []
    for r in range(8):
        for c in range(8):
            if board[r][c].lower() == player.lower():
                # Проверяем возможные радиусы (для дамок до 7)
                max_dist = 8 if board[r][c].isupper() else 3
                for dr in range(-max_dist, max_dist):
                    for dc in range(-max_dist, max_dist):
                        nr, nc = r + dr, c + dc
                        if check_move_validity(board, (r, c), (nr, nc), player):
                            moves.append(((r, c), (nr, nc)))
    return moves

def execute_move(board, start, end):
    sr, sc = start
    er, ec = end
    piece = board[sr][sc]

    # Если это прыжок (взятие)
    if abs(er - sr) >= 2:
        step_r = 1 if er > sr else -1
        step_c = 1 if ec > sc else -1
        curr_r, curr_c = sr + step_r, sc + step_c
        while curr_r != er:
            board[curr_r][curr_c] = ' '
            curr_r += step_r
            curr_c += step_c

    board[er][ec] = piece
    board[sr][sc] = ' '

    # Превращение в дамку
    if piece == 'w' and er == 0: board[er][ec] = 'W'
    if piece == 'b' and er == 7: board[er][ec] = 'B'

def evaluate_move(board, move, player):
    start, end = move
    score = 0
    # Взятие - высший приоритет
    if abs(end[0] - start[0]) >= 2: score += 100
    # Дамка - очень хорошо
    if player == 'b' and end[0] == 7: score += 50
    # Центр поля - стратегически лучше
    if 2 <= end[1] <= 5: score += 10
    return score

def main():
    board = create_board()
    print("1. Игрок vs Игрок\n2. Игрок vs Умный Бот")
    mode = input("Выбор: ")
    turn = 'w'

    while True:
        print_board(board)
        moves = get_valid_moves(board, turn)

        if not moves:
            print(f"Игрок {turn} проиграл! Нет ходов.")
            break

        if mode == '2' and turn == 'b':
            print("Бот думает...")
            time.sleep(0.8)
            # Сортируем ходы по оценке
            moves.sort(key=lambda m: evaluate_move(board, m, 'b'), reverse=True)
            best_moves = [m for m in moves if evaluate_move(board, m, 'b') == evaluate_move(board, moves[0], 'b')]
            start, end = random.choice(best_moves)
        else:
            print(f"Ход {turn}")
            try:
                inp = input("Ход (строка,столб куда_стр,куда_ст): ").split()
                start = tuple(map(int, inp[0].split(',')))
                end = tuple(map(int, inp[1].split(',')))
                if (start, end) not in moves:
                    print("Неверный ход!"); time.sleep(1); continue
            except:
                print("Ошибка ввода!"); time.sleep(1); continue

        execute_move(board, start, end)
        turn = 'b' if turn == 'w' else 'w'

if __name__ == "__main__":
    main()