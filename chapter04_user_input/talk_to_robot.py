# --- Talking to Robo-Pal ---

# 1. Ask for a name
name = input("Hi! I am Robo-Pal. What is your name? ")
print("Nice to meet you, " + name + "! 👋")

# 2. Ask for a number (age)
# We use int() to turn the text into a number
age_text = input("How old are you? ")
age = int(age_text)

print("Wow, " + str(age) + " is a great age!")

# 3. Simple Math with input
score_now = 100
print("\nYour current score is 100.")
extra_points = input("How many extra points did you find? ")

# We can do this in one line: convert to int immediately
total_score = score_now + int(extra_points)

print("Your new total score is: " + str(total_score) + "! ✨")

# Fun Fact: str() turns a number back into text so we can print it with other words.
