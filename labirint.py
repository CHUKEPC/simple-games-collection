import pygame
import random

# Настройки
TILE_SIZE = 30
FPS = 60

# Цвета
WHITE = (240, 240, 240)
BLACK = (20, 20, 20)
BLUE  = (0, 150, 255)
RED   = (255, 60, 60)
GRAY  = (80, 80, 80)

class MazeGenerator:
    def __init__(self, cols, rows):
        self.cols = cols
        self.rows = rows
        self.grid = [[1] * cols for _ in range(rows)]

    def generate(self):
        # Начальная точка
        stack = [(1, 1)]
        self.grid[1][1] = 0

        while stack:
            cx, cy = stack[-1]
            neighbors = []

            # Проверка соседей через одну клетку (для создания проходов)
            for dx, dy in [(-2, 0), (2, 0), (0, -2), (0, 2)]:
                nx, ny = cx + dx, cy + dy
                if 0 < nx < self.cols - 1 and 0 < ny < self.rows - 1 and self.grid[ny][nx] == 1:
                    neighbors.append((nx, ny))

            if neighbors:
                nx, ny = random.choice(neighbors)
                # Убираем стену между текущей и выбранной клеткой
                self.grid[cy + (ny - cy) // 2][cx + (nx - cx) // 2] = 0
                self.grid[ny][nx] = 0
                stack.append((nx, ny))
            else:
                stack.pop()
        return self.grid

class Game:
    def __init__(self):
        pygame.init()
        self.level = 1
        self.cols, self.rows = 15, 11  # Начальный размер
        self.reset_level()
        self.font = pygame.font.SysFont("Arial", 24)

    def reset_level(self):
        # Создаем новый лабиринт
        gen = MazeGenerator(self.cols, self.rows)
        self.maze = gen.generate()

        # Обновляем размеры экрана под новый лабиринт
        self.width = self.cols * TILE_SIZE
        self.height = self.rows * TILE_SIZE + 50 # Запас снизу для текста
        self.screen = pygame.display.set_mode((self.width, self.height))

        # Позиции
        self.player_pos = [1, 1]
        self.exit_pos = [self.cols - 2, self.rows - 2]
        # Гарантируем, что выход всегда будет свободным путем
        self.maze[self.exit_pos[1]][self.exit_pos[0]] = 0

    def draw(self):
        self.screen.fill(BLACK)

        # Рисуем лабиринт
        for y, row in enumerate(self.maze):
            for x, tile in enumerate(row):
                rect = pygame.Rect(x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE)
                if tile == 1:
                    pygame.draw.rect(self.screen, GRAY, rect)

        # Рисуем выход
        exit_rect = pygame.Rect(self.exit_pos[0] * TILE_SIZE, self.exit_pos[1] * TILE_SIZE, TILE_SIZE, TILE_SIZE)
        pygame.draw.rect(self.screen, RED, exit_rect)

        # Рисуем игрока
        player_rect = pygame.Rect(self.player_pos[0] * TILE_SIZE, self.player_pos[1] * TILE_SIZE, TILE_SIZE, TILE_SIZE)
        pygame.draw.rect(self.screen, BLUE, player_rect)

        # Текст уровня
        level_text = self.font.render(f"Уровень: {self.level} | Размер: {self.cols}x{self.rows}", True, WHITE)
        self.screen.blit(level_text, (10, self.height - 40))

        pygame.display.flip()

    def run(self):
        clock = pygame.time.Clock()
        running = True

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                if event.type == pygame.KEYDOWN:
                    dx, dy = 0, 0
                    if event.key == pygame.K_LEFT:  dx = -1
                    if event.key == pygame.K_RIGHT: dx = 1
                    if event.key == pygame.K_UP:    dy = -1
                    if event.key == pygame.K_DOWN:  dy = 1

                    # Проверка стен
                    new_x = self.player_pos[0] + dx
                    new_y = self.player_pos[1] + dy
                    if self.maze[new_y][new_x] == 0:
                        self.player_pos = [new_x, new_y]

            # Проверка финиша
            if self.player_pos == self.exit_pos:
                self.level += 1
                self.cols += 4 # Увеличиваем сложность
                self.rows += 2
                self.reset_level()

            self.draw()
            clock.tick(FPS)

        pygame.quit()

if __name__ == "__main__":
    Game().run()