# ============================================================
#                    EDUTRACK
#              STUDENT MANAGEMENT SYSTEM
# ============================================================

student_info = {}

PASS_MARKS = 33
MAX_MARKS = 100


# ------------------------------------------------------------
# 1. UTILITY FUNCTIONS
# ------------------------------------------------------------

def line():
    print("=" * 55)


def heading(title):
    line()
    print(title.center(55))
    line()


def get_integer(prompt, minimum=None):
    while True:
        try:
            value = int(input(prompt))

            if minimum is not None and value < minimum:
                print(f"Please enter a number greater than or equal to {minimum}.")
                continue

            return value

        except ValueError:
            print("Invalid input! Please enter a whole number.")


def get_marks(prompt):
    while True:
        try:
            marks = float(input(prompt))

            if 0 <= marks <= MAX_MARKS:
                return marks

            print("Marks must be between 0 and 100.")

        except ValueError:
            print("Invalid marks! Please enter a valid number.")


def get_student_percentage(details):
    marks = details["marks"]

    if not marks:
        return 0

    total = sum(marks.values())
    maximum = len(marks) * MAX_MARKS

    return (total / maximum) * 100


def is_student_passed(details):
    marks = details["marks"]

    if not marks:
        return False

    return all(mark >= PASS_MARKS for mark in marks.values())


# ------------------------------------------------------------
# 2. DISPLAY FUNCTIONS
# ------------------------------------------------------------

def show_menu():
    heading("EDUTRACK - MAIN MENU")

    print("""
    1. Add Student
    2. View All Students
    3. Calculate Results
    4. Class Leaderboard
    5. Search Student
    6. Update Student
    7. Delete Student
    8. Exit
    """)

    line()


def display_student(roll_number, details):
    print(f"\nRoll Number : {roll_number}")
    print(f"Name        : {details['name']}")

    print("\nSubject Marks:")

    for subject, mark in details["marks"].items():
        print(f"  {subject:<20} {mark:.2f}/{MAX_MARKS}")

    total = sum(details["marks"].values())
    maximum = len(details["marks"]) * MAX_MARKS

    if maximum > 0:
        percentage = get_student_percentage(details)

        print(f"\nTotal Marks : {total:.2f}/{maximum}")
        print(f"Percentage  : {percentage:.2f}%")

        if is_student_passed(details):
            print("Result      : PASS")
        else:
            print("Result      : FAIL")


# ------------------------------------------------------------
# 3. ADD STUDENT
# ------------------------------------------------------------

def add_student():
    heading("ADD NEW STUDENT")

    roll_number = get_integer("Enter Roll Number: ", 1)

    if roll_number in student_info:
        print("\nThis Roll Number Already Exists!")
        return

    name = input("Enter Student Name: ").strip()

    while not name:
        print("Name cannot be empty.")
        name = input("Enter Student Name: ").strip()

    number_of_subjects = get_integer(
        "Enter Number of Subjects: ", 1
    )

    marks = {}

    for i in range(number_of_subjects):
        print(f"\nSubject {i + 1}")

        while True:
            subject = input("Enter Subject Name: ").strip()

            if not subject:
                print("Subject name cannot be empty.")
            elif subject in marks:
                print("This subject has already been entered.")
            else:
                break

        mark = get_marks(f"Enter marks for {subject}: ")

        marks[subject] = mark

    student_info[roll_number] = {
        "name": name,
        "marks": marks
    }

    print("\nStudent Added Successfully!")


# ------------------------------------------------------------
# 4. VIEW ALL STUDENTS
# ------------------------------------------------------------

def view_students():
    heading("ALL STUDENTS")

    if not student_info:
        print("No students data added yet.")
        return

    for roll_number, details in student_info.items():
        display_student(roll_number, details)
        print("-" * 55)

    print(f"\nTotal Students: {len(student_info)}")


# ------------------------------------------------------------
# 5. CALCULATE RESULTS
# ------------------------------------------------------------

def calculate_results():
    heading("STUDENT RESULTS")

    if not student_info:
        print("No students data added yet.")
        return

    for roll_number, details in student_info.items():
        display_student(roll_number, details)
        print("-" * 55)


# ------------------------------------------------------------
# 6. FIND TOP 3 STUDENTS
# ------------------------------------------------------------

def find_topper():
    heading("CLASS LEADERBOARD")

    if not student_info:
        print("No students data added yet.")
        return

    leaderboard = []

    for roll_number, details in student_info.items():
        percentage = get_student_percentage(details)

        leaderboard.append(
            (percentage, roll_number, details["name"])
        )

    leaderboard.sort(reverse=True)

    positions = ["1st", "2nd", "3rd"]

    for i, student in enumerate(leaderboard[:3]):
        percentage, roll_number, name = student

        print(f"\n{positions[i]} POSITION")
        print(f"Name       : {name}")
        print(f"Roll Number: {roll_number}")
        print(f"Percentage : {percentage:.2f}%")

    print("\n" + "=" * 55)


# ------------------------------------------------------------
# 7. SEARCH STUDENT
# ------------------------------------------------------------

def search_student():
    heading("SEARCH STUDENT")

    if not student_info:
        print("No students data added yet.")
        return

    roll_number = get_integer("Enter Roll Number to Search: ", 1)

    if roll_number in student_info:
        print("\nStudent Found!")

        display_student(
            roll_number,
            student_info[roll_number]
        )

    else:
        print("\nStudent Not Found!")


# ------------------------------------------------------------
# 8. UPDATE STUDENT
# ------------------------------------------------------------

def update_student():
    heading("UPDATE STUDENT")

    if not student_info:
        print("No students data added yet.")
        return

    roll_number = get_integer("Enter Roll Number: ", 1)

    if roll_number not in student_info:
        print("\nStudent Not Found!")
        return

    details = student_info[roll_number]

    display_student(roll_number, details)

    print("""
    1. Update Student Name
    2. Update Subject Marks
    3. Go Back
    """)

    choice = get_integer("Choose an option: ", 1)

    if choice == 1:
        new_name = input("Enter New Student Name: ").strip()

        if new_name:
            details["name"] = new_name
            print("\nStudent Name Updated Successfully!")
        else:
            print("Name cannot be empty.")

    elif choice == 2:

        print("\nAvailable Subjects:")

        subjects = list(details["marks"].keys())

        for i, subject in enumerate(subjects, start=1):
            print(f"{i}. {subject}")

        subject_choice = get_integer(
            "\nChoose Subject Number: ", 1
        )

        if subject_choice > len(subjects):
            print("Invalid Subject Selection!")
            return

        selected_subject = subjects[subject_choice - 1]

        print(f"\nCurrent Marks: {details['marks'][selected_subject]}")

        new_marks = get_marks("Enter New Marks: ")

        details["marks"][selected_subject] = new_marks

        print("\nSubject Marks Updated Successfully!")

    elif choice == 3:
        print("Returning to Main Menu...")

    else:
        print("Invalid Choice!")


# ------------------------------------------------------------
# 9. DELETE STUDENT
# ------------------------------------------------------------

def delete_student():
    heading("DELETE STUDENT")

    if not student_info:
        print("No students data added yet.")
        return

    roll_number = get_integer("Enter Roll Number: ", 1)

    if roll_number not in student_info:
        print("\nStudent Not Found!")
        return

    details = student_info[roll_number]

    print("\nStudent Details:")
    print("Name:", details["name"])
    print("Roll Number:", roll_number)

    confirmation = input(
        "\nAre you sure you want to delete this student? (yes/no): "
    ).strip().lower()

    if confirmation == "yes":
        del student_info[roll_number]
        print("\nStudent Deleted Successfully!")

    else:
        print("\nDeletion Cancelled.")


# ------------------------------------------------------------
# 10. MAIN PROGRAM
# ------------------------------------------------------------

def main():

    while True:

        show_menu()

        choice = get_integer("Enter Your Choice: ", 1)

        if choice == 1:
            add_student()

        elif choice == 2:
            view_students()

        elif choice == 3:
            calculate_results()

        elif choice == 4:
            find_topper()

        elif choice == 5:
            search_student()

        elif choice == 6:
            update_student()

        elif choice == 7:
            delete_student()

        elif choice == 8:
            heading("THANK YOU FOR USING EDUTRACK")
            print("Have a great day!")
            break

        else:
            print("Invalid Choice! Please select 1-8.")

        input("\nPress Enter to return to Main Menu...")


# ------------------------------------------------------------
# PROGRAM ENTRY POINT
# ------------------------------------------------------------

if __name__ == "__main__":
    main()
