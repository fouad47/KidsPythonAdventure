# --- Robo-Pal's School Records ---

class Student:
    # 1. Class Variable (Shared by all students)
    school_name = "Super Robot Academy"

    # 2. Constant (Something that never changes)
    MAX_LIVES = 3

    def __init__(self, name):
        self.name = name # Instance variable (Unique to each student)

# --- Let's see how they work ---

# We don't even need to create a student to see the school name!
print("Welcome to: " + Student.school_name)
print("The max lives in our game is: " + str(Student.MAX_LIVES))

# Now let's create two students
s1 = Student("Sparky")
s2 = Student("Bolt")

print("\n" + s1.name + " goes to " + s1.school_name)
print(s2.name + " goes to " + s2.school_name)

# If we change the school name for the class...
Student.school_name = "Magic Code High"

# ... it changes for EVERYONE!
print("\n--- The school name changed! ---")
print(s1.name + " now goes to " + s1.school_name)
print(s2.name + " now goes to " + s2.school_name)
