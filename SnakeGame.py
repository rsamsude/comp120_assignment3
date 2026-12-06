from tkinter import *
from abc import ABC, abstractmethod
import random

# -----------------------------
# ABSTRACTION
# -----------------------------
class GameObject(ABC):

    @abstractmethod
    def draw(self):
        pass


# -----------------------------
# INHERITANCE + POLYMORPHISM
# -----------------------------
class Snake(GameObject):

    def __init__(self):
        self.body = [(100, 100)]
        self.direction = "Right"

    def move(self):

        x, y = self.body[0]

        if self.direction == "Up":
            y -= 20
        elif self.direction == "Down":
            y += 20
        elif self.direction == "Left":
            x -= 20
        elif self.direction == "Right":
            x += 20

        self.body.insert(0, (x, y))
        self.body.pop()

    def grow(self):
        self.body.append(self.body[-1])

    def draw(self):  # polymorphism
        for x, y in self.body:
            canvas.create_rectangle(
                x, y,
                x + 20, y + 20,
                fill="green"
            )


class Food(GameObject):

    def __init__(self):
        self.respawn()

    def respawn(self):
        self.x = random.randint(0, 19) * 20
        self.y = random.randint(0, 19) * 20

    def draw(self):  # polymorphism
        canvas.create_oval(
            self.x, self.y,
            self.x + 20, self.y + 20,
            fill="red"
        )


# -----------------------------
# ENCAPSULATION
# -----------------------------
class ScoreManager:

    def __init__(self):
        self.__score = 0

    def add_point(self):
        self.__score += 1

    def get_score(self):
        return self.__score


# -----------------------------
# GAME CLASS
# -----------------------------
class Game:

    def __init__(self):

        self.snake = Snake()
        self.food = Food()
        self.score_manager = ScoreManager()

        self.running = True

        window.bind("<Up>", self.up)
        window.bind("<Down>", self.down)
        window.bind("<Left>", self.left)
        window.bind("<Right>", self.right)

        self.update_game()

    def up(self, event):
        self.snake.direction = "Up"

    def down(self, event):
        self.snake.direction = "Down"

    def left(self, event):
        self.snake.direction = "Left"

    def right(self, event):
        self.snake.direction = "Right"

    def update_game(self):

        if not self.running:
            return

        self.snake.move()

        head_x, head_y = self.snake.body[0]

        # food collision
        if head_x == self.food.x and head_y == self.food.y:
            self.snake.grow()
            self.food.respawn()
            self.score_manager.add_point()

        # wall collision
        if (
            head_x < 0 or
            head_x >= 400 or
            head_y < 0 or
            head_y >= 400
        ):
            self.game_over()
            return

        self.draw()

        window.after(150, self.update_game)

    def draw(self):

        canvas.delete("all")

        self.snake.draw()
        self.food.draw()

        canvas.create_text(
            50,
            10,
            text=f"Score: {self.score_manager.get_score()}",
            fill="white"
        )

    def game_over(self):

        self.running = False

        canvas.delete("all")

        canvas.create_text(
            200,
            200,
            text="GAME OVER",
            fill="red",
            font=("Arial", 24)
        )


# -----------------------------
# TKINTER WINDOW
# -----------------------------
window = Tk()
window.title("Snake Game")

canvas = Canvas(
    window,
    width=400,
    height=400,
    bg="black"
)

canvas.pack()

game = Game()

window.mainloop()

from tkinter import *
from abc import ABC, abstractmethod
import random

# -----------------------------
# ABSTRACTION
# -----------------------------
class GameObject(ABC):

    @abstractmethod
    def draw(self):
        pass


# -----------------------------
# INHERITANCE + POLYMORPHISM
# -----------------------------
class Snake(GameObject):

    def __init__(self):
        self.body = [(100, 100)]
        self.direction = "Right"

    def move(self):

        x, y = self.body[0]

        if self.direction == "Up":
            y -= 20
        elif self.direction == "Down":
            y += 20
        elif self.direction == "Left":
            x -= 20
        elif self.direction == "Right":
            x += 20

        self.body.insert(0, (x, y))
        self.body.pop()

    def grow(self):
        self.body.append(self.body[-1])

    def draw(self):  # polymorphism
        for x, y in self.body:
            canvas.create_rectangle(
                x, y,
                x + 20, y + 20,
                fill="green"
            )


class Food(GameObject):

    def __init__(self):
        self.respawn()

    def respawn(self):
        self.x = random.randint(0, 19) * 20
        self.y = random.randint(0, 19) * 20

    def draw(self):  # polymorphism
        canvas.create_oval(
            self.x, self.y,
            self.x + 20, self.y + 20,
            fill="red"
        )


# -----------------------------
# ENCAPSULATION
# -----------------------------
class ScoreManager:

    def __init__(self):
        self.__score = 0

    def add_point(self):
        self.__score += 1

    def get_score(self):
        return self.__score


# -----------------------------
# GAME CLASS
# -----------------------------
class Game:

    def __init__(self):

        self.snake = Snake()
        self.food = Food()
        self.score_manager = ScoreManager()

        self.running = True

        window.bind("<Up>", self.up)
        window.bind("<Down>", self.down)
        window.bind("<Left>", self.left)
        window.bind("<Right>", self.right)

        self.update_game()

    def up(self, event):
        self.snake.direction = "Up"

    def down(self, event):
        self.snake.direction = "Down"

    def left(self, event):
        self.snake.direction = "Left"

    def right(self, event):
        self.snake.direction = "Right"

    def update_game(self):

        if not self.running:
            return

        self.snake.move()

        head_x, head_y = self.snake.body[0]

        # food collision
        if head_x == self.food.x and head_y == self.food.y:
            self.snake.grow()
            self.food.respawn()
            self.score_manager.add_point()

        # wall collision
        if (
            head_x < 0 or
            head_x >= 400 or
            head_y < 0 or
            head_y >= 400
        ):
            self.game_over()
            return

        self.draw()

        window.after(150, self.update_game)

    def draw(self):

        canvas.delete("all")

        self.snake.draw()
        self.food.draw()

        canvas.create_text(
            50,
            10,
            text=f"Score: {self.score_manager.get_score()}",
            fill="white"
        )

    def game_over(self):

        self.running = False

        canvas.delete("all")

        canvas.create_text(
            200,
            200,
            text="GAME OVER",
            fill="red",
            font=("Arial", 24)
        )


# -----------------------------
# TKINTER WINDOW
# -----------------------------
window = Tk()
window.title("Snake Game")

canvas = Canvas(
    window,
    width=400,
    height=400,
    bg="black"
)

canvas.pack()

game = Game()

window.mainloop()
