# --- The Game Controller Rules ---

from abc import ABC, abstractmethod

# This is our "Rule Book" (Interface)
class GameController(ABC):
    @abstractmethod
    def press_jump(self):
        pass

    @abstractmethod
    def press_attack(self):
        pass

# Now we make different controllers that FOLLOW the rules
class Keyboard(GameController):
    def press_jump(self):
        print("Keyboard: Pressing SPACE to jump! ⌨️")
    
    def press_attack(self):
        print("Keyboard: Clicking Mouse to attack! ⚔️")

class Joystick(GameController):
    def press_jump(self):
        print("Joystick: Pressing Green Button to jump! 🕹️")

    def press_attack(self):
        print("Joystick: Pressing Trigger to attack! 🔫")

# --- Let's test our controllers ---

my_keys = Keyboard()
my_joy = Joystick()

print("Testing Controller 1:")
my_keys.press_jump()

print("\nTesting Controller 2:")
my_joy.press_attack()

# See? Different devices, same buttons (names). That's an interface!
