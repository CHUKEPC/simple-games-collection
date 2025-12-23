import pygame
import random

# Константы
TILE_SIZE = 40
WIDTH, HEIGHT = 18, 12
SCREEN_WIDTH = WIDTH * TILE_SIZE
SCREEN_HEIGHT = HEIGHT * TILE_SIZE + 40

# Цвета
COLOR_BG = (20, 20, 25)
COLOR_WALL = (60, 60, 70)
COLOR_PLAYER = (0, 255, 100)
COLOR_ENEMY = (255, 50, 50)
COLOR_EXIT = (255, 200, 0)
COLOR_TEXT = (240, 240, 240)
COLOR_HP_BAR = (255, 0, 0)

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Roguelike")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("Verdana", 18, bold=True)

        self.level_num = 1
        self.player_hp = 20
        self.max_player_hp = 20
        self.player_pos = [1, 1]

        self.walls = []
        self.enemies = []
        self.exit_pos = [WIDTH - 2, HEIGHT - 2]

        self.init_level()

    def is_reachable(self, start, target, walls):
        """Проверка, есть ли путь между двумя точками"""
        queue = [tuple(start)]
        visited = {tuple(start)}
        while queue:
            curr = queue.pop(0)
            if list(curr) == target: return True
            for dx, dy in [(0,1), (0,-1), (1,0), (-1,0)]:
                nxt = (curr[0] + dx, curr[1] + dy)
                if (0 <= nxt[0] < WIDTH and 0 <= nxt[1] < HEIGHT and
                    list(nxt) not in walls and nxt not in visited):
                    visited.add(nxt)
                    queue.append(nxt)
        return False

    def init_level(self):
        self.player_pos = [1, 1]
        while True:
            self.walls = []
            # Стены по краям
            for x in range(WIDTH):
                for y in range(HEIGHT):
                    if x == 0 or x == WIDTH - 1 or y == 0 or y == HEIGHT - 1:
                        self.walls.append([x, y])

            # Случайные внутренние стены
            for _ in range(int(WIDTH * HEIGHT * 0.28)):
                wx, wy = random.randint(1, WIDTH-2), random.randint(1, HEIGHT-2)
                if [wx, wy] not in [[1, 1], self.exit_pos]:
                    if [wx, wy] not in self.walls:
                        self.walls.append([wx, wy])

            if self.is_reachable(self.player_pos, self.exit_pos, self.walls):
                break

        # Спавн врагов с проверкой доступности
        self.enemies = []
        enemies_to_spawn = 2 + self.level_num
        attempts = 0
        while len(self.enemies) < enemies_to_spawn and attempts < 100:
            ex, ey = random.randint(1, WIDTH-2), random.randint(1, HEIGHT-2)
            if ([ex, ey] not in self.walls and [ex, ey] != self.player_pos and
                [ex, ey] != self.exit_pos and self.is_reachable([ex, ey], self.player_pos, self.walls)):
                max_h = 4 + self.level_num
                self.enemies.append({"pos": [ex, ey], "hp": max_h, "max_hp": max_h})
            attempts += 1

    def move_player(self, dx, dy):
        new_pos = [self.player_pos[0] + dx, self.player_pos[1] + dy]

        # Бой
        for e in self.enemies[:]:
            if e["pos"] == new_pos:
                e["hp"] -= 2
                if e["hp"] <= 0:
                    self.enemies.remove(e)
                return True

        if new_pos not in self.walls:
            self.player_pos = new_pos
            if self.player_pos == self.exit_pos:
                self.level_num += 1
                self.player_hp = min(self.max_player_hp, self.player_hp + 5) # Лечим при переходе
                self.init_level()
            return True
        return False

    def move_enemies(self):
        for e in self.enemies:
            dx = self.player_pos[0] - e["pos"][0]
            dy = self.player_pos[1] - e["pos"][1]

            # Определяем направление движения к игроку
            step_x = (dx // abs(dx)) if dx != 0 else 0
            step_y = (dy // abs(dy)) if dy != 0 else 0

            # Пробуем пойти по той оси, где расстояние больше
            if abs(dx) > abs(dy): move = [step_x, 0]
            else: move = [0, step_y]

            new_pos = [e["pos"][0] + move[0], e["pos"][1] + move[1]]

            if new_pos == self.player_pos:
                self.player_hp -= 1
            elif new_pos not in self.walls and not any(en["pos"] == new_pos for en in self.enemies):
                e["pos"] = new_pos

    def draw(self):
        self.screen.fill(COLOR_BG)

        # Стены и Выход
        for wall in self.walls:
            pygame.draw.rect(self.screen, COLOR_WALL, (wall[0]*TILE_SIZE+1, wall[1]*TILE_SIZE+1, TILE_SIZE-2, TILE_SIZE-2))
        pygame.draw.rect(self.screen, COLOR_EXIT, (self.exit_pos[0]*TILE_SIZE+5, self.exit_pos[1]*TILE_SIZE+5, TILE_SIZE-10, TILE_SIZE-10), 4)

        # Враги с индикаторами здоровья
        for e in self.enemies:
            x, y = e["pos"][0]*TILE_SIZE, e["pos"][1]*TILE_SIZE
            pygame.draw.ellipse(self.screen, COLOR_ENEMY, (x+5, y+5, TILE_SIZE-10, TILE_SIZE-10))

            # Полоска здоровья (красный фон, белая текущая жизнь)
            bar_width = TILE_SIZE - 10
            pygame.draw.rect(self.screen, COLOR_HP_BAR, (x+5, y, bar_width, 4))
            current_health_width = bar_width * (e["hp"] / e["max_hp"])
            if current_health_width > 0:
                pygame.draw.rect(self.screen, (255, 255, 255), (x+5, y, current_health_width, 4))

        # Игрок
        pygame.draw.rect(self.screen, COLOR_PLAYER, (self.player_pos[0]*TILE_SIZE+4, self.player_pos[1]*TILE_SIZE+4, TILE_SIZE-8, TILE_SIZE-8))

        # Текст
        status = self.font.render(f"Уровень: {self.level_num}   HP: {self.player_hp}", True, COLOR_TEXT)
        self.screen.blit(status, (15, SCREEN_HEIGHT - 32))

        pygame.display.flip()

    def run(self):
        while True:
            turn_taken = False
            for event in pygame.event.get():
                if event.type == pygame.QUIT: return
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP: turn_taken = self.move_player(0, -1)
                    if event.key == pygame.K_DOWN: turn_taken = self.move_player(0, 1)
                    if event.key == pygame.K_LEFT: turn_taken = self.move_player(-1, 0)
                    if event.key == pygame.K_RIGHT: turn_taken = self.move_player(1, 0)

            if turn_taken:
                self.move_enemies()
                if self.player_hp <= 0:
                    print(f"Поражение! Уровень: {self.level_num}")
                    return

            self.draw()
            self.clock.tick(30)

if __name__ == "__main__":
    Game().run()