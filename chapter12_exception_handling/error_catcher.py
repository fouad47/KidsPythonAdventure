# --- Robo-Pal the Error Catcher ---

print("Robo-Pal is ready to do some math!\n")

try:
    # Let's try something that might go wrong
    number_text = input("Please enter a number to divide 100 by: ")
    number = int(number_text) # This might fail if you type "Hello"
    
    result = 100 / number     # This might fail if you type "0"
    print("Success! 100 divided by " + number_text + " is " + str(result))

except ValueError:
    # This runs if the user didn't type a number
    print("Oops! That's not a number. Please type digits like 1, 2, 3! 🔢")

except ZeroDivisionError:
    # This runs if the user typed 0
    print("Oh no! You can't divide by zero! That's like trying to share 100 cookies with 0 people. 🍪")

except Exception as e:
    # This runs for any other mistake
    print("Something else went wrong: " + str(e))

finally:
    # This ALWAYS runs, no matter what
    print("\nRobo-Pal is still awake and happy! 🤖")

# See? The program didn't crash even if we made a mistake!
