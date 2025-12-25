# --- The Secret Diary Box ---

class SecretDiary:
    def __init__(self, owner):
        self.owner = owner
        # The underscore _ means this is a 'secret' (Encapsulation)
        self._diary_text = "I love learning Python! 🐍"

    # People can't see the diary directly, but they can use this 'getter'
    def read_diary(self, password):
        if password == "magic":
            print(self.owner + "'s Diary says: " + self._diary_text)
        else:
            print("Wrong password! No peeking! ❌")

    # People can't change the diary directly, but they can use this 'setter'
    def write_in_diary(self, password, new_text):
        if password == "magic":
            self._diary_text = new_text
            print("Diary updated! ✅")
        else:
            print("Wrong password! You can't write here! ❌")

# --- Let's try it out ---
my_box = SecretDiary("Sam")

# Try to read without password
my_box.read_diary("cupcake")

# Try to read WITH password
my_box.read_diary("magic")

# Update the diary
my_box.write_in_diary("magic", "I am going to build a robot today!")
my_box.read_diary("magic")
