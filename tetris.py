import tkinter as tk
import random

# Настройки игры
WIDTH = 10
HEIGHT = 20
TILE_SIZE = 30

# Фигуры (координаты блоков относительно центра)
SHAPES = {
    "I": [(0, -1), (0, 0), (0, 1), (0, 2)],
    "O": [(0, 0), (1, 0), (0, 1), (1, 1)],
    "T": [(-1, 0), (0, 0), (1, 0), (0, 1)],
    "S": [(0, 0), (1, 0), (0, 1), (-1, 1)],
    "Z": [(0, 0), (-1, 0), (0, 1), (1, 1)],
    "J": [(0, -1), (0, 0), (0, 1), (-1, 1)],
    "L": [(0, -1), (0, 0), (0, 1), (1, 1)],
}

COLORS = ["#FF0D72", "#0DC2FF", "#0DFF72", "#F538FF", "#FF8E0D", "#FFE138", "#3877FF"]

class Tetris:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Tetris")

        # Холст для рисования
        self.canvas = tk.Canvas(root, width=WIDTH*TILE_SIZE, height=HEIGHT*TILE_SIZE, bg="#202028")
        self.canvas.pack()

        self.board = [[None for _ in range(WIDTH)] for _ in range(HEIGHT)]
        self.current_piece = None
        self.score = 0

        self.root.bind("<Key>", self.handle_events)
        self.spawn_piece()
        self.game_loop()

    def spawn_piece(self):
        shape_name = random.choice(list(SHAPES.keys()))
        self.current_piece = {
            "coords": list(SHAPES[shape_name]),
            "color": random.choice(COLORS),
            "x": WIDTH // 2,
            "y": 1
        }
        # Проверка на Game Over
        if not self.is_valid_move(0, 0):
            self.canvas.create_text(WIDTH*TILE_SIZE//2, HEIGHT*TILE_SIZE//2,
                                   text="GAME OVER", fill="white", font=("Arial", 24))
            self.current_piece = None

    def is_valid_move(self, dx, dy, piece_coords=None):
        if piece_coords is None:
            piece_coords = self.current_piece["coords"]

        for px, py in piece_coords:
            nx, ny = self.current_piece["x"] + px + dx, self.current_piece["y"] + py + dy
            if nx < 0 or nx >= WIDTH or ny >= HEIGHT:
                return False
            if ny >= 0 and self.board[ny][nx]:
                return False
        return True

    def rotate_piece(self):
        # Математический поворот на 90 градусов: (x, y) -> (-y, x)
        new_coords = [(-y, x) for x, y in self.current_piece["coords"]]
        if self.is_valid_move(0, 0, new_coords):
            self.current_piece["coords"] = new_coords

    def move_piece(self, dx, dy):
        if self.is_valid_move(dx, dy):
            self.current_piece["x"] += dx
            self.current_piece["y"] += dy
            return True
        elif dy > 0: # Если упал на препятствие
            self.freeze_piece()
            self.clear_lines()
            self.spawn_piece()
        return False

    def freeze_piece(self):
        for px, py in self.current_piece["coords"]:
            x, y = self.current_piece["x"] + px, self.current_piece["y"] + py
            if y >= 0:
                self.board[y][x] = self.current_piece["color"]

    def clear_lines(self):
        new_board = [row for row in self.board if any(cell is None for cell in row)]
        lines_cleared = HEIGHT - len(new_board)
        for _ in range(lines_cleared):
            new_board.insert(0, [None for _ in range(WIDTH)])
        self.board = new_board
        self.score += lines_cleared * 100

    def handle_events(self, event):
        if not self.current_piece: return
        if event.keysym == "Left": self.move_piece(-1, 0)
        if event.keysym == "Right": self.move_piece(1, 0)
        if event.keysym == "Down": self.move_piece(0, 1)
        if event.keysym == "Up": self.rotate_piece()
        self.draw()

    def draw(self):
        self.canvas.delete("all")
        # Рисуем застывшие блоки
        for y, row in enumerate(self.board):
            for x, color in enumerate(row):
                if color:
                    self.draw_tile(x, y, color)
        # Рисуем текущую фигуру
        if self.current_piece:
            for px, py in self.current_piece["coords"]:
                self.draw_tile(self.current_piece["x"] + px, self.current_piece["y"] + py, self.current_piece["color"])

        self.canvas.create_text(40, 10, text=f"Score: {self.score}", fill="white")

    def draw_tile(self, x, y, color):
        self.canvas.create_rectangle(x*TILE_SIZE, y*TILE_SIZE, (x+1)*TILE_SIZE, (y+1)*TILE_SIZE,
                                     fill=color, outline="#111")

    def game_loop(self):
        if self.current_piece:
            self.move_piece(0, 1)
            self.draw()
        self.root.after(500, self.game_loop)

if __name__ == "__main__":
    root = tk.Tk()
    game = Tetris(root)
    root.mainloop()