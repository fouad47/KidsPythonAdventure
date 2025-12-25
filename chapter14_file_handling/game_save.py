# --- Robo-Pal's Secret Save File ---

file_name = "high_score.txt"

# 1. WRITING to a file
# 'w' means Write
print("Saving your score...")
with open(file_name, "w") as my_file:
    my_file.write("High Score: 5000\n")
    my_file.write("Player: Robo-Hero\n")
print("Score saved to high_score.txt! 💾")

# 2. READING from a file
# 'r' means Read
print("\nReading the saved score...")
with open(file_name, "r") as my_file:
    content = my_file.read()
    print("--- FILE CONTENT ---")
    print(content)
    print("--------------------")

# Now even if you close the program, the file is still there! 
# You can open it in Notepad to see for yourself.
