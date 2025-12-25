# --- The Toy Car Factory ---

# This is our Blueprint (Class)
class ToyCar:
    # This special part sets up the car when it's born
    def __init__(self, color, brand):
        self.color = color
        self.brand = brand
        self.speed = 0 # All cars start at 0 speed

    # This is what the car can DO (Method)
    def drive(self):
        self.speed = 50
        print("The " + self.color + " " + self.brand + " is driving! Vroom vroom! 🏎️")

    def stop(self):
        self.speed = 0
        print("The car has stopped. 🛑")

# --- Now let's build some real cars (Objects) ---

# Car 1
red_car = ToyCar("Red", "Speedy")
print("We built a " + red_car.color + " car named " + red_car.brand)
red_car.drive()

# Car 2
blue_car = ToyCar("Blue", "Lightning")
print("\nWe built a " + blue_car.color + " car named " + blue_car.brand)
blue_car.stop()

# See? One blueprint, two different cars!
