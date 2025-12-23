import tkinter as tk
from tkinter import messagebox
import random

class SeaBattle:
    def __init__(self, root):
        self.root = root
        self.root.title("Морской Бой")
        self.size = 10
        self.cell_size = 30

        # Данные для ИИ
        self.targets_stack = [] # Список клеток, которые нужно проверить (вокруг раненого)
        self.last_hits = []    # Список текущих попаданий в один корабль

        self.player_field = [[0]*self.size for _ in range(self.size)]
        self.bot_field = [[0]*self.size for _ in range(self.size)]

        self.setup_ui()
        self.place_ships(self.player_field)
        self.place_ships(self.bot_field)
        self.draw_field(self.canvas_player, self.player_field, show_ships=True)
        self.draw_field(self.canvas_bot, self.bot_field)

    def setup_ui(self):
        self.frame = tk.Frame(self.root)
        self.frame.pack(padx=10, pady=10)
        tk.Label(self.frame, text="Ваше поле").grid(row=0, column=0)
        self.canvas_player = tk.Canvas(self.frame, width=300, height=300, bg="white")
        self.canvas_player.grid(row=1, column=0, padx=5)
        tk.Label(self.frame, text="Поле противника").grid(row=0, column=1)
        self.canvas_bot = tk.Canvas(self.frame, width=300, height=300, bg="white")
        self.canvas_bot.grid(row=1, column=1, padx=5)
        self.canvas_bot.bind("<Button-1>", self.player_shoot)

    def place_ships(self, field):
        ships = [4, 3, 3, 2, 2, 2, 1, 1, 1, 1]
        for ship_len in ships:
            placed = False
            while not placed:
                vert = random.choice([True, False])
                r = random.randint(0, 9 - (ship_len-1 if vert else 0))
                c = random.randint(0, 9 - (0 if vert else ship_len-1))
                if self.can_place(field, r, c, ship_len, vert):
                    for i in range(ship_len):
                        field[r + (i if vert else 0)][c + (0 if vert else i)] = 1
                    placed = True

    def can_place(self, field, r, c, length, vert):
        for i in range(-1, length + 1):
            for j in range(-1, 2):
                curr_r = r + (i if vert else j)
                curr_c = c + (j if vert else i)
                if 0 <= curr_r < 10 and 0 <= curr_c < 10:
                    if field[curr_r][curr_c] == 1: return False
        return True

    def get_ship_cells(self, field, r, c):
        ship_cells = []
        q = [(r, c)]
        visited = {(r, c)}
        while q:
            curr_r, curr_c = q.pop()
            ship_cells.append((curr_r, curr_c))
            for dr, dc in [(0,1), (0,-1), (1,0), (-1,0)]:
                nr, nc = curr_r + dr, curr_c + dc
                if 0 <= nr < 10 and 0 <= nc < 10:
                    if (nr, nc) not in visited and field[nr][nc] in [1, 3, 4]:
                        visited.add((nr, nc))
                        q.append((nr, nc))
        return ship_cells

    def mark_destroyed(self, field, r, c):
        cells = self.get_ship_cells(field, r, c)
        if any(field[cr][cc] == 1 for cr, cc in cells):
            return False
        for cr, cc in cells:
            field[cr][cc] = 4
            for dr in range(-1, 2):
                for dc in range(-1, 2):
                    nr, nc = cr + dr, cc + dc
                    if 0 <= nr < 10 and 0 <= nc < 10:
                        if field[nr][nc] == 0: field[nr][nc] = 2
        return True

    def draw_field(self, canvas, field, show_ships=False):
        canvas.delete("all")
        colors = {0: "white", 1: "gray" if show_ships else "white", 2: "#add8e6", 3: "pink", 4: "red"}
        for r in range(10):
            for c in range(10):
                x1, y1 = c * 30, r * 30
                canvas.create_rectangle(x1, y1, x1+30, y1+30, outline="black", fill=colors[field[r][c]])

    def player_shoot(self, event):
        c, r = event.x // 30, event.y // 30
        if not (0 <= r < 10 and 0 <= c < 10) or self.bot_field[r][c] >= 2: return
        if self.bot_field[r][c] == 1:
            self.bot_field[r][c] = 3
            self.mark_destroyed(self.bot_field, r, c)
            self.draw_field(self.canvas_bot, self.bot_field)
            if self.check_win(self.bot_field): messagebox.showinfo("Победа!", "Вы выиграли!")
        else:
            self.bot_field[r][c] = 2
            self.draw_field(self.canvas_bot, self.bot_field)
            self.root.after(500, self.bot_shoot)

    def bot_shoot(self):
        # Выбираем цель
        if self.targets_stack:
            # Если есть несколько попаданий, фильтруем стек, чтобы бить по линии
            hits = [(r, c) for r in range(10) for c in range(10) if self.player_field[r][c] == 3]
            if len(hits) > 1:
                self.filter_targets_by_line(hits)

            r, c = self.targets_stack.pop(0)
        else:
            while True:
                r, c = random.randint(0, 9), random.randint(0, 9)
                if self.player_field[r][c] < 2: break

        if self.player_field[r][c] == 1: # Попал
            self.player_field[r][c] = 3
            is_dead = self.mark_destroyed(self.player_field, r, c)

            if is_dead:
                self.targets_stack = []
            else:
                # Добавляем соседей при первом или последующих попаданиях
                for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < 10 and 0 <= nc < 10 and self.player_field[nr][nc] < 2:
                        if (nr, nc) not in self.targets_stack:
                            self.targets_stack.append((nr, nc))

            self.draw_field(self.canvas_player, self.player_field, True)
            if self.check_win(self.player_field):
                messagebox.showinfo("Поражение", "Бот уничтожил ваш флот!")
            else:
                self.root.after(500, self.bot_shoot)
        else: # Промах
            self.player_field[r][c] = 2
            self.draw_field(self.canvas_player, self.player_field, True)

    def filter_targets_by_line(self, hits):
        """Оставляет в стеке только те клетки, которые лежат на линии попаданий."""
        r_coords = [h[0] for h in hits]
        c_coords = [h[1] for h in hits]

        is_horizontal = all(r == r_coords[0] for r in r_coords)
        is_vertical = all(c == c_coords[0] for c in c_coords)

        new_targets = []
        for (tr, tc) in self.targets_stack:
            if is_horizontal and tr == r_coords[0]:
                new_targets.append((tr, tc))
            elif is_vertical and tc == c_coords[0]:
                new_targets.append((tr, tc))

        # Обновляем стек только если нашли подходящие цели на линии
        if new_targets:
            self.targets_stack = new_targets

    def check_win(self, field):
        return not any(1 in row for row in field)

if __name__ == "__main__":
    root = tk.Tk()
    SeaBattle(root)
    root.mainloop()