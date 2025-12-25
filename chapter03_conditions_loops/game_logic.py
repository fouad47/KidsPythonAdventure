# --- Robo-Pal's Decision and Loop Adventure ---

# --- PART 1: The Magic Door (Decisions) ---
has_key = True

print("Robo-Pal reaches a magic door...")

if has_key == True:
    print("Click! The door opens. You win a prize! 🎁")
else:
    print("The door is locked. You need to find a key! 🔑")

# --- PART 2: Jumping (Loops) ---
print("\nRobo-Pal is doing exercise!")

# The 'for' loop runs a specific number of times
print("Counting jumps:")
for jump in range(1, 6): # This counts from 1 to 5
    print("Jump number:", jump)

# The 'while' loop runs as long as something is true
lives = 3
print("\nOh no! Robo-Pal is losing lives...")
while lives > 0:
    print("Lives left:", lives)
    lives = lives - 1 # We lose one life each time

print("Game Over! But don't worry, you can play again!")
