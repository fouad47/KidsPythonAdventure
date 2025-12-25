# --- The Game Level Picker ---

from enum import Enum

# This is our list of choices
class GameLevel(Enum):
    EASY = 1
    MEDIUM = 2
    HARD = 3

# --- Let's use our choices ---

current_level = GameLevel.EASY

print("You are currently playing on:", current_level.name)

if current_level == GameLevel.EASY:
    print("Don't worry, the monsters are very slow! 🐢")
elif current_level == GameLevel.HARD:
    print("Watch out! The monsters are super fast! 🐉")

# Enums help us keep our code clean and avoid mistakes.
# Try to change current_level to GameLevel.HARD and see what happens!
