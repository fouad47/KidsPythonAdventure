# --- 🏫 ROBO-PAL'S SCHOOL MANAGER 🏫 ---

import os

# --- 1. THE CLASSES (OOP) ---
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return "Student: " + self.name + " (Age: " + str(self.age) + ")"

class School:
    def __init__(self, school_name):
        self.school_name = school_name
        self.students = []

    def add_student(self, student):
        self.students.append(student)
        print("Welcome " + student.name + " to " + self.school_name + "! 🎒")

    # --- 2. FILE HANDLING ---
    def save_records(self):
        with open("school_records.txt", "w") as f:
            for s in self.students:
                f.write(s.name + "," + str(s.age) + "\n")
        print("Records saved to school_records.txt! 💾")

# --- 3. MAIN PROGRAM ---
def main():
    print("Welcome to the Robot School Manager 2000!")
    my_school = School("Code Adventure Academy")

    # --- 4. EXCEPTION HANDLING ---
    try:
        num = int(input("How many students do you want to add? "))
        for i in range(num):
            name = input("Enter student name: ")
            age = int(input("Enter student age: "))
            my_school.add_student(Student(name, age))
        
        my_school.save_records()

    except ValueError:
        print("Oops! Please type numbers for age and count! ❌")

# --- 5. AUTOMATED TESTS ---
def run_automation_test():
    print("\n--- 🤖 RUNNING AUTOMATED SCHOOL CHECK ---")
    test_school = School("Test Academy")
    test_student = Student("Testy", 10)
    
    # Test 1: Check if adding student works
    test_school.add_student(test_student)
    if len(test_school.students) == 1:
        print("Test 1 (Add Student): PASS ✅")
    else:
        print("Test 1 (Add Student): FAIL ❌")

    # Test 2: Check if name is correct
    if test_school.students[0].name == "Testy":
        print("Test 2 (Name Check): PASS ✅")
    else:
        print("Test 2 (Name Check): FAIL ❌")
    
    print("--- 🤖 CHECK FINISHED ---")

# Start the program!
if __name__ == "__main__":
    run_automation_test() # First, the robot checks the code
    print("\n")
    main()                # Then, the user plays with the program
