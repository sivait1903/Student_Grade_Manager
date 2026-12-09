# grade_manager.py

# STORAGE: a list of (name, mark) pairs.
# A list allows two students with the same name (e.g. two Priyas),
# because each entry is separate. A dictionary would overwrite one of them.
students = []


def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


def add_student():
    # Ask for the name until it has letters only (spaces allowed between words)
    while True:
        name = input("Enter student name: ").strip()

        if name == "":
            print("Name cannot be empty.")
        elif not name.replace(" ", "").isalpha():
            print("Name must contain letters only (no numbers or special characters).")
        else:
            break

    # ... the mark-asking code stays the same below

    # Ask for the mark until it is a number from 0 to 100
    while True:
        text = input("Enter mark (0-100): ").strip()
        try:
            mark = float(text)
        except ValueError:
            print("Please enter a number, not text like 'abc'.")
            continue

        if mark < 0 or mark > 100:
            print("Mark must be between 0 and 100.")
        else:
            break

    students.append((name, mark))
    print("Student added!")


def show_results():
    if len(students) == 0:
        print("No students yet. Add some first.")
        return

    print()
    print(f"{'Name':<15}{'Mark':>6}{'Grade':>8}")
    print("-" * 29)
    for name, mark in students:
        print(f"{name:<15}{mark:>6g}{get_grade(mark):>8}")
    print("-" * 29)

    marks = [mark for name, mark in students]
    average = sum(marks) / len(marks)
    print(f"Average: {average:.1f}   Highest: {max(marks):g}   Lowest: {min(marks):g}")


# MENU LOOP
while True:
    print()
    print("1. Add student")
    print("2. Show results")
    print("3. Quit")
    choice = input("Choose an option: ").strip()

    if choice == "1":
        add_student()
    elif choice == "2":
        show_results()
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Enter 1, 2 or 3.")