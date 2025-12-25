# --- The Magic Button Mystery ---

class Robot:
    def push_red_button(self):
        print("Robot: *Clank clank* I am walking! 🤖")

class MusicPlayer:
    def push_red_button(self):
        print("Music Player: *La la la* I am playing a song! 🎵")

class LightBulb:
    def push_red_button(self):
        print("Light Bulb: *Flash!* I am shining bright! 💡")

# --- Let's put them in a list and push the button! ---

toys = [Robot(), MusicPlayer(), LightBulb()]

print("Let's push the red button on all our toys!\n")

for toy in toys:
    # We call the SAME function name on every toy
    toy.push_red_button()

# See? One name, many different results! That's Polymorphism.
