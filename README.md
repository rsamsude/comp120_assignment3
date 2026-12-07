Game title: Snake Charm
Group 3: Ruqayya Samsudeen, Dasilver Latty, Habeeb Oyewusi
Game Description: The goal of the game is to feed the snake and avoid crashing into the wall or itself
                    Different colored blocks of food allows the user to score different scores added to the total
                    each time the snake eats food blocks. The user can also have a highscore. If the user loses the 
                    game they can start a new game simply by pressing "R" and the game will reset
                    
Game rules: Feeds the snake food and avoid crashing. The snake grows in size every block of food it eats
            
Red food (apple) = 10 pts grows by 1, Yellow food (golden apple) = 25 pts grows by 2. 
Game ends ifthe wall or coils into itself.
Controls: The arrow keys as well as "a" = left, "w" = up, "s" = down and "d" = right"r" = restart
Main classes are: Snake - holds all the attributes of the snake, direction it moves and how much it growsFood - contains the attributes of the food, and subclass food typesGame class - holds the game attributes, self (snake), root is the game windowcols the number of columns in the game window, rows in the game screen

Abstraction: base class sets the required methods for every game object and define methods that child classes must implement.
Polymorphism: is shown through the draw() and effect() methods, where different classes use the same method names but perform different actions.
Inheritance: is shown when classes inherit from other classes. For example, Snake and Food inherit from Entity, while Apple and GoldenApple inherit from Food. This allows child classes to reuse code from their parent classes.
Encapsulation: is shown in the Snake class by using attributes such as _body, _dir, and _next_dir. These values are managed through class methods like move() and turn() instead of being changed directly from outside the class.

Importance:Libraries used were ABC, random and tkinter
Repository URL https://github.com/rsamsude/comp120_assignment3/                   
