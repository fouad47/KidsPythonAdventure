# --- Robo-Pal the Multi-Tasker ---

import threading
import time

# Task 1: Playing Music
def play_music():
    for i in range(5):
        print("🎵 Music is playing... La la la!")
        time.sleep(1) # Wait 1 second

# Task 2: Dancing/Moving
def robot_dance():
    for i in range(5):
        print("💃 Robo-Pal is dancing! Shake shake!")
        time.sleep(1) # Wait 1 second

# --- Running them at the SAME TIME ---

# We create two 'threads' (like two workers)
music_worker = threading.Thread(target=play_music)
dance_worker = threading.Thread(target=robot_dance)

print("Starting the show!\n")

# Tell the workers to start working
music_worker.start()
dance_worker.start()

# Wait for both workers to finish
music_worker.join()
dance_worker.join()

print("\nThe show is over! Great job, Robo-Pal!")
