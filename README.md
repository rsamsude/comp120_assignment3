# comp120_assignment3
COMP120_versioncontrol.
from abc import ABC, abstractmethod
from collections import deque
import random
import sys
import pygame


# =====================================================================
# 1. ABSTRACTION
# Base classes define the required interface without concrete behavior.
# =====================================================================

class GameEntity(ABC):
    """Abstract base class for any object rendered on the game grid."""

    def __init__(self, cell_size: int):
        self._cell_size = cell_size

    @abstractmethod
    def update(self) -> None:
        """Advance entity state by one tick."""

    @abstractmethod
    def draw(self, surface: pygame.Surface) -> None:
        """Render the entity onto the game surface."""


class Food(GameEntity, ABC):
    """Abstract food item that also inherits from GameEntity."""

    def __init__(self, position: tuple[int, int], cell_size: int, color: tuple[int, int, int]):
        super().__init__(cell_size)
        self._position = position
        self._color = color

    @property
    def position(self) -> tuple[int, int]:
        return self._position

    @abstractmethod
    def apply_effect(self, game: "SnakeGame") -> None:
        """Apply a distinct gameplay effect when eaten."""

    def update(self) -> None:
        # Static food items do not move on their own by default.
        pass

    def draw(self, surface: pygame.Surface) -> None:
        col, row = self._position
        rect = pygame.Rect(
            col * self._cell_size + 2,
            row * self._cell_size + 2,
            self._cell_size - 4,
            self._cell_size - 4,
        )
        pygame.draw.rect(surface, self._color, rect, border_radius=4)


# =====================================================================
# 2. INHERITANCE & 3. ENCAPSULATION
# Subclasses specialize behavior; internal state is guarded via
# properties and validated direction/score rules.
# =====================================================================

class Snake(GameEntity):
    """Encapsulates snake segments, movement rules, and growth state."""

    OPPOSITES = {
        (1, 0): (-1, 0),
        (-1, 0): (1, 0),
        (0, 1): (0, -1),
        (0, -1): (0, 1),
    }

    def __init__(self, start_pos: tuple[int, int], cell_size: int):
        super().__init__(cell_size)
        self._segments: deque[tuple[int, int]] = deque(
            [start_pos, (start_pos[0] - 1, start_pos[1]), (start_pos[0] - 2, start_pos[1])]
        )
        self._direction: tuple[int, int] = (1, 0)
        self._pending_direction: tuple[int, int] = (1, 0)
        self._growth_pending: int = 0
        self._alive: bool = True

    @property
    def head(self) -> tuple[int, int]:
        return self._segments[0]

    @property
    def body(self) -> set[tuple[int, int]]:
        # Expose body cells without the head for self-collision checks.
        return set(list(self._segments)[1:])

    @property
    def segments(self) -> list[tuple[int, int]]:
        return list(self._segments)

    @property
    def is_alive(self) -> bool:
        return self._alive

    def kill(self) -> None:
        self._alive = False

    def grow(self, amount: int = 1) -> None:
        self._growth_pending += amount

    def shrink(self, amount: int = 1) -> bool:
        """Remove tail segments; returns False if the snake becomes too short."""
        for _ in range(amount):
            if len(self._segments) <= 1:
                return False
            self._segments.pop()
        return True

    def queue_direction(self, new_dir: tuple[int, int]) -> None:
        """Prevent instant 180-degree reversal into the snake's own neck."""
        if new_dir in self.OPPOSITES and self.OPPOSITES[new_dir] != self._direction:
            self._pending_direction = new_dir

    def update(self) -> None:
        if not self._alive:
            return
        self._direction = self._pending_direction
        new_head = (self.head[0] + self._direction[0], self.head[1] + self._direction[1])
        self._segments.appendleft(new_head)

        if self._growth_pending > 0:
            self._growth_pending -= 1
        else:
            self._segments.pop()

    def draw(self, surface: pygame.Surface) -> None:
        for index, (col, row) in enumerate(self._segments):
            color = (74, 222, 128) if index == 0 else (34, 197, 94)
            rect = pygame.Rect(
                col * self._cell_size + 1,
                row * self._cell_size + 1,
                self._cell_size - 2,
                self._cell_size - 2,
            )
            pygame.draw.rect(surface, color, rect, border_radius=5)


class NormalFood(Food):
    def __init__(self, position: tuple[int, int], cell_size: int):
        super().__init__(position, cell_size, color=(248, 113, 113))  # Red

    def apply_effect(self, game: "SnakeGame") -> None:
        game.snake.grow(1)
        game.add_score(10)


class BonusFood(Food):
    def __init__(self, position: tuple[int, int], cell_size: int):
        super().__init__(position, cell_size, color=(250, 204, 21))  # Gold

    def apply_effect(self, game: "SnakeGame") -> None:
        game.snake.grow(2)
        game.add_score(25)


class ShrinkFood(Food):
    def __init__(self, position: tuple[int, int], cell_size: int):
        super().__init__(position, cell_size, color=(96, 165, 250))  # Blue

    def apply_effect(self, game: "SnakeGame") -> None:
        if not game.snake.shrink(1):
            game.snake.kill()
        game.add_score(15)


# =====================================================================
# 4. POLYMORPHISM & GAME LOOP
# Entities are updated and drawn uniformly; food effects are dispatched
# through `food.apply_effect(self)` without type-checking branches.
# =====================================================================

class SnakeGame:
    def __init__(self, cols: int = 24, rows: int = 20, cell_size: int = 28, fps: int = 10):
        pygame.init()
        self._cols = cols
        self._rows = rows
        self._cell_size = cell_size
        self._fps = fps
        self._width = cols * cell_size
        self._height = rows * cell_size

        self._screen = pygame.display.set_mode((self._width, self._height + 40))
        pygame.display.set_caption("OOP Snake")
        self._clock = pygame.time.Clock()
        self._font = pygame.font.SysFont("consolas", 20)

        self.reset()

    @property
    def snake(self) -> Snake:
        return self._snake

    @property
    def score(self) -> int:
        return self._score

    def add_score(self, points: int) -> None:
        self._score = max(0, self._score + points)

    def reset(self) -> None:
        self._score = 0
        self._snake = Snake((self._cols // 2, self._rows // 2), self._cell_size)
        self._food: Food = self._spawn_food()

    def _spawn_food(self) -> Food:
        occupied = set(self._snake.segments)
        free_cells = [
            (c, r)
            for c in range(self._cols)
            for r in range(self._rows)
            if (c, r) not in occupied
        ]
        pos = random.choice(free_cells) if free_cells else (0, 0)
        roll = random.random()
        if roll < 0.65:
            return NormalFood(pos, self._cell_size)
        if roll < 0.85:
            return BonusFood(pos, self._cell_size)
        return ShrinkFood(pos, self._cell_size)

    def _handle_events(self) -> None:
        key_dirs = {
            pygame.K_UP: (0, -1),
            pygame.K_w: (0, -1),
            pygame.K_DOWN: (0, 1),
            pygame.K_s: (0, 1),
            pygame.K_LEFT: (-1, 0),
            pygame.K_a: (-1, 0),
            pygame.K_RIGHT: (1, 0),
            pygame.K_d: (1, 0),
        }
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key in key_dirs:
                    self._snake.queue_direction(key_dirs[event.key])
                elif event.key == pygame.K_r and not self._snake.is_alive:
                    self.reset()

    def _check_collisions(self) -> None:
        hx, hy = self._snake.head
        hit_wall = hx < 0 or hx >= self._cols or hy < 0 or hy >= self._rows
        hit_self = self._snake.head in self._snake.body
        if hit_wall or hit_self:
            self._snake.kill()
            return

        if self._snake.head == self._food.position:
            # Polymorphic dispatch: each Food subclass defines its own effect.
            self._food.apply_effect(self)
            if self._snake.is_alive:
                self._food = self._spawn_food()

    def _draw_hud(self) -> None:
        pygame.draw.rect(self._screen, (30, 41, 59), (0, self._height, self._width, 40))
        status = f"Score: {self._score}"
        if not self._snake.is_alive:
            status += "  |  GAME OVER (Press R to restart)"
        label = self._font.render(status, True, (248, 250, 252))
        self._screen.blit(label, (12, self._height + 10))

    def run(self) -> None:
        while True:
            self._handle_events()
            if self._snake.is_alive:
                entities: list[GameEntity] = [self._snake, self._food]
                for entity in entities:
                    entity.update()
                self._check_collisions()

            self._screen.fill((15, 23, 42))
            entities = [self._snake, self._food]
            for entity in entities:
                entity.draw(self._screen)
            self._draw_hud()

            pygame.display.flip()
            self._clock.tick(self._fps)


if __name__ == "__main__":
    SnakeGame().run()
