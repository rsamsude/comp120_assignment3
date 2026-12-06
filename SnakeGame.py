import tkinter as tk
import random
from abc import ABC, abstractmethod

# --- 1. ABSTRACTION (Abstract Base Class) ---
class GameObject(ABC):
    def __init__(self, canvas, color):
        self.canvas = canvas
        self.color = color

    @abstractmethod
    def draw(self):
        """Each game object must implement its own way of drawing itself."""
        pass

# --- 2. INHERITANCE ---
class Food(GameObject):
    def __init__(self, canvas):
        # Call parent constructor
        super().__init__(canvas, "red")
        self.position = [0, 0]
        self.spawn_id = None
        self.randomize_position()

    def randomize_position(self):
        x = random.randint(0, 19) * 20
        y = random.randint(0, 19) * 20
        self.position = [x, y]

    # --- 3. POLYMORPHISM (Custom Draw for Food) ---
    def draw(self):
        if self.spawn_id:
            self.canvas.delete(self.spawn_id)
        x, y = self.position
        self.spawn_id = self.canvas.create_oval(
            x, y, x + 20, y + 20, fill=self.color, outline="white"
        )

# --- 2. INHERITANCE & 4. ENCAPSULATION ---
class Snake(GameObject):
    def __init__(self, canvas):
        super().__init__(canvas, "green")
        # Encapsulated state (internal attributes modified through public methods)
        self._direction = "Right"
        self._body = [[100, 100], [80, 100], [60, 100]]
        self._segments = []

    @property
    def head(self):
        return self._body[0]

    @property
    def body(self):
        return self._body

    def set_direction(self, new_direction):
        # Restrict invalid direction changes (e.g., cannot turn directly backward)
        opposites = {"Up": "Down", "Down": "Up", "Left": "Right", "Right": "Left"}
        if new_direction != opposites.get(self._direction):
            self._direction = new_direction

    def move(self):
        head_x, head_y = self.head
        if self._direction == "Up":
            new_head = [head_x, head_y - 20]
        elif self._direction == "Down":
            new_head = [head_x, head_y + 20]
        elif self._direction == "Left":
            new_head = [head_x - 20, head_y]
        elif self._direction == "Right":
            new_head = [head_x + 20, head_y]

        self._body.insert(0, new_head)

    def shrink(self):
        self._body.pop()

    # --- 3. POLYMORPHISM (Custom Draw for Snake) ---
    def draw(self):
        # Clear previous body representation
        for segment in self._segments:
            self.canvas.delete(segment)
        self._segments.clear()

        # Redraw current snake coordinates
        for segment in self._body:
            x, y = segment
            rect = self.canvas.create_rectangle(
                x, y, x + 20, y + 20, fill=self.color, outline="black"
            )
            self._segments.append(rect)

# --- Game Engine ---
class SnakeGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Python OOP Snake Game")
        
        self.canvas = tk.Canvas(root, width=400, height=400, bg="black")
        self.canvas.pack()

        self.snake = Snake(self.canvas)
        self.food = Food(self.canvas)
        
        self.score = 0
        self.score_label = tk.Label(root, text=f"Score: {self.score}", font=("Arial", 14))
        self.score_label.pack()

        self.is_game_over = False
        
        # Bind keys
        self.root.bind("<Left>", lambda e: self.snake.set_direction("Left"))
        self.root.bind("<Right>", lambda e: self.snake.set_direction("Right"))
        self.root.bind("<Up>", lambda e: self.snake.set_direction("Up"))
        self.root.bind("<Down>", lambda e: self.snake.set_direction("Down"))

        self.update()

    def check_collisions(self):
        head_x, head_y = self.snake.head

        # Wall Collisions
        if head_x < 0 or head_x >= 400 or head_y < 0 or head_y >= 400:
            return True

        # Self Collisions
        if self.snake.head in self.snake.body[1:]:
            return True

        return False

    def update(self):
        if self.is_game_over:
            return

        self.snake.move()

        # Check if Snake ate the Food
        if self.snake.head == self.food.position:
            self.score += 10
            self.score_label.config(text=f"Score: {self.score}")
            self.food.randomize_position()
        else:
            self.snake.shrink()

        # Check for Game Over conditions
        if self.check_collisions():
            self.is_game_over = True
            self.canvas.create_text(
                200, 200, text="GAME OVER", fill="white", font=("Arial", 24), justify="center"
            )
            return

        # Draw game elements using polymorphism
        self.snake.draw()
        self.food.draw()

        # Call itself recursively to animate
        self.root.after(150, self.update)

# Run the Game
if __name__ == "__main__":
    # Note: Running Tkinter inside non-interactive notebooks might require a virtual display / desktop environment.
    try:
        root = tk.Tk()
        game = SnakeGame(root)
        root.mainloop()
    except Exception as e:
        print("Could not start GUI window. Ensure a display server/environment is available.\n", e)