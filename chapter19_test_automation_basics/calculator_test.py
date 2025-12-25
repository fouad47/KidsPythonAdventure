# --- Robo-Pal the Tester ---

# This is the "App" we want to test
class MagicCalculator:
    def add(self, a, b):
        return a + b
    
    def subtract(self, a, b):
        return a - b

# --- THIS IS OUR AUTOMATION ROBOT ---
def run_tests():
    calc = MagicCalculator()
    print("--- 🤖 STARTING AUTOMATION TESTS 🤖 ---")

    # TEST CASE 1: Adding numbers
    print("\nTest 1: Check if 10 + 5 = 15")
    expected = 15
    actual = calc.add(10, 5)

    if actual == expected:
        print("RESULT: PASS! ✅")
    else:
        print("RESULT: FAIL! ❌ (Expected " + str(expected) + " but got " + str(actual) + ")")

    # TEST CASE 2: Subtracting numbers
    print("\nTest 2: Check if 20 - 7 = 13")
    expected = 13
    actual = calc.subtract(20, 7)

    if actual == expected:
        print("RESULT: PASS! ✅")
    else:
        print("RESULT: FAIL! ❌")

    # TEST CASE 3: A test that FAILS (on purpose to show how it looks)
    print("\nTest 3: Check if 1 + 1 = 3 (Wait, this should fail!)")
    expected = 3
    actual = calc.add(1, 1)

    if actual == expected:
        print("RESULT: PASS! ✅")
    else:
        print("RESULT: FAIL! ❌ (Caught a bug! 🐛)")

    print("\n--- TESTS FINISHED ---")

# Run the automation robot!
run_tests()
