# --- The Animal Family ---

# The Parent Class
class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(self.name + " is eating... Yum yum! 🍎")

    def breathe(self):
        print(self.name + " is breathing... In and out. 💨")

# The Child Class (Dog) inherits from Animal
class Dog(Animal):
    def bark(self):
        print(self.name + " says: Woof! Woof! 🐕")

# The Child Class (Cat) inherits from Animal
class Cat(Animal):
    def meow(self):
        print(self.name + " says: Meow! 🐈")

# --- Let's see them in action ---

my_dog = Dog("Buddy")
my_dog.breathe() # Dog inherited this!
my_dog.eat()     # Dog inherited this too!
my_dog.bark()    # Dog's own special skill

print("\n---")

my_cat = Cat("Whiskers")
my_cat.eat()     # Cat inherited this!
my_cat.meow()    # Cat's own special skill
# my_cat.bark()  # This would fail! Cats don't bark.
