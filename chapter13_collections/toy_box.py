# --- Robo-Pal's Great Organizer ---

# 1. The LIST (ORDERED)
toy_box = ["LEGO", "Teddy Bear", "Robot"]
print("In my toy box, I have:", toy_box)

toy_box.append("Puzzle") # Adding a new toy
print("I found a Puzzle! Now I have:", toy_box)
print("The first toy is:", toy_box[0])

# 2. The DICTIONARY (KEY-VALUE)
robot_stats = {
    "name": "Robo-Pal",
    "version": 2.0,
    "happy": True
}
print("\nRobot Stats:", robot_stats)
print("My name is:", robot_stats["name"])

# 3. The SET (UNIQUE)
# Sometimes we collect stones. We only care about the KIND of stones we have.
stones = {"Moonstone", "Quartz", "Quartz"} # Notice Quartz is twice!
print("\nMy unique stone collection (Python removes duplicates!):", stones)

# Let's count how many things we have
print("\nI have " + str(len(toy_box)) + " toys in my box!")
