# --- The Shape Idea (Abstraction) ---

# We need a special tool for Abstraction
from abc import ABC, abstractmethod

# This is our abstract class. It's just an IDEA.
class Shape(ABC):
    @abstractmethod
    def show_shape(self):
        pass # We don't know how to show it yet!

# Now we make real shapes based on the idea
class Square(Shape):
    def show_shape(self):
        print("I am a Square! I have 4 equal sides. ⏹️")

class Circle(Shape):
    def show_shape(self):
        print("I am a Circle! I am round. ⏺️")

# --- Let's try it ---

# my_shape = Shape() # This would FAIL! You can't create an "Idea".

my_square = Square()
my_square.show_shape()

my_circle = Circle()
my_circle.show_shape()

# Abstraction helps us plan our code before we build it!
