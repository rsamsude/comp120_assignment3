# Ruqayya S - Testing how to use tkinter to create the GUI window and graphics
import tkinter as tk
#import random

# -----------------------------
# Game settings
# -----------------------------
WIDTH = 300
HEIGHT = 300

# -----------------------------
# GUI window
# -----------------------------

window = tk.Tk()
window.title('Snake Game')
window.geometry('300x300')

canvas = tk.Canvas(window, width=WIDTH, height=HEIGHT, bg='pink')
canvas.pack()

# -----------------------------
# Display score
# -----------------------------

score_text = canvas.create_text(50,30, text='score: 0', font=("Arial", 13))


# -----------------------------
# Create Snake
# -----------------------------

class Snake():
    def __init__(self, canvas):
        self.canvas = canvas
        self.body = [(100,100),(80,100),(60,100)]
        self.direction = 'Right'
        
    def draw(self):
        for x,y in self.body:
            
            self.canvas.create_rectangle(x, y, x+20, y+20, fill='black', outline='white')
            
    def change_direction(self, new_direction):
        if new_direction != self.direction:
            self.direction = new_direction
            
        
            

snake = Snake(canvas)
window.bind('<Up>', lambda event: snake.change_direction('Up'))
window.bind('<Down>', lambda event: snake.change_direction('Down'))
window.bind('<Left>', lambda event: snake.change_direction('Left'))
window.bind('<Right>', lambda event: snake.change_direction('Right'))
snake.draw()

window.mainloop()
