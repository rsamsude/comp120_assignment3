from abc import ABC, abstractmethod
import random
import tkinter as tk


# 1. ABSTRACTION: base class sets the required methods for every game object
class Entity(ABC):
    def __init__(self, size: int):
        self.size = size

    @abstractmethod
    def draw(self, canvas: tk.Canvas) -> None:
        pass


# 2. INHERITANCE + 3. ENCAPSULATION: snake hides its internal body & direction rules
class Snake(Entity):
    OPPOSITES = {(1, 0): (-1, 0), (-1, 0): (1, 0), (0, 1): (0, -1), (0, -1): (0, 1)}

    def __init__(self, start: tuple[int, int], size: int):
        super().__init__(size)
        self._body = [start, (start[0] - 1, start[1]), (start[0] - 2, start[1])]
        self._dir = (1, 0)
        self._next_dir = (1, 0)

    @property
    def head(self) -> tuple[int, int]:
        return self._body[0]

    @property
    def body(self) -> list[tuple[int, int]]:
        return list(self._body)

    def turn(self, new_dir: tuple[int, int]) -> None:
        if new_dir in self.OPPOSITES and self.OPPOSITES[new_dir] != self._dir:
            self._next_dir = new_dir

    def move(self, grow: bool = False) -> None:
        self._dir = self._next_dir
        new_head = (self.head[0] + self._dir[0], self.head[1] + self._dir[1])
        self._body.insert(0, new_head)
        if not grow:
            self._body.pop()

    def draw(self, canvas: tk.Canvas) -> None:
        for i, (c, r) in enumerate(self._body):
            color = "#4ade80" if i == 0 else "#22c55e"
            canvas.create_rectangle(
                c * self.size + 1, r * self.size + 1,
                (c + 1) * self.size - 1, (r + 1) * self.size - 1,
                fill=color, outline="", tags="game"
            )


# 2. INHERITANCE + 4. POLYMORPHISM: each food subclass defines its own effect()
class Food(Entity, ABC):
    def __init__(self, pos: tuple[int, int], size: int, color: str):
        super().__init__(size)
        self.pos = pos
        self.color = color

    @abstractmethod
    def effect(self, game: "Game") -> None:
        pass

    def draw(self, canvas: tk.Canvas) -> None:
        c, r = self.pos
        canvas.create_rectangle(
            c * self.size + 3, r * self.size + 3,
            (c + 1) * self.size - 3, (r + 1) * self.size - 3,
            fill=self.color, outline="", tags="game"
        )


class Apple(Food):
    def __init__(self, pos: tuple[int, int], size: int):
        super().__init__(pos, size, "#f87171")  # Red: +10 pts, grow by 1

    def effect(self, game: "Game") -> None:
        game.score += 10
        game.grow_next = True


class GoldenApple(Food):
    def __init__(self, pos: tuple[int, int], size: int):
        super().__init__(pos, size, "#facc15")  # Gold: +25 pts, grow by 2

    def effect(self, game: "Game") -> None:
        game.score += 25
        game.extra_growth += 2
        game.grow_next = True


class Game:
    def __init__(self, root: tk.Tk, cols: int = 20, rows: int = 20, size: int = 26):
        self.root, self.cols, self.rows, self.size = root, cols, rows, size
        self.root.title("Simple OOP Snake")
        self.label = tk.Label(root, text="", font=("Consolas", 12), bg="#1e293b", fg="white")
        self.label.pack(fill="x", pady=2)
        self.canvas = tk.Canvas(root, width=cols * size, height=rows * size, bg="#0f172a")
        self.canvas.pack()

        keys = {
            "<Up>": (0, -1), "<w>": (0, -1),
            "<Down>": (0, 1), "<s>": (0, 1),
            "<Left>": (-1, 0), "<a>": (-1, 0),
            "<Right>": (1, 0), "<d>": (1, 0),
        }
        for k, d in keys.items():
            root.bind(k, lambda _e, direction=d: self.snake.turn(direction))
        root.bind("<r>", lambda _e: self.reset())

        self.reset()
        self.loop()

    def reset(self) -> None:
        self.score = 0
        self.grow_next = False
        self.extra_growth = 0
        self.alive = True
        self.snake = Snake((self.cols // 2, self.rows // 2), self.size)
        self.food = self.spawn_food()

    def spawn_food(self) -> Food:
        taken = set(self.snake.body)
        free = [(c, r) for c in range(self.cols) for r in range(self.rows) if (c, r) not in taken]
        pos = random.choice(free) if free else (0, 0)
        return GoldenApple(pos, self.size) if random.random() < 0.25 else Apple(pos, self.size)

    def loop(self) -> None:
        if self.alive:
            grow = self.grow_next or self.extra_growth > 0
            self.snake.move(grow=grow)
            self.grow_next = False
            if self.extra_growth > 0:
                self.extra_growth -= 1

            hx, hy = self.snake.head
            if hx < 0 or hx >= self.cols or hy < 0 or hy >= self.rows or self.snake.head in self.snake.body[1:]:
                self.alive = False
            elif self.snake.head == self.food.pos:
                self.food.effect(self)  # Polymorphic call: Apple vs GoldenApple
                self.food = self.spawn_food()

        self.canvas.delete("game")
        for entity in (self.snake, self.food):  # Polymorphic draw()
            entity.draw(self.canvas)

        status = f"Score: {self.score}" + ("  |  Game Over (Press R)" if not self.alive else "")
        self.label.config(text=status)
        self.root.after(120, self.loop)


if __name__ == "__main__":
    win = tk.Tk()
    Game(win)
    win.mainloop()