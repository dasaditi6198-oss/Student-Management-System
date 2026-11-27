
def calculate_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 40:
        return "D"
    else:
        return "F"


def add_student(students):
    while True:
        roll = input("Enter Roll Number: ").strip()
        if not roll.isdigit():
            print("Error: Roll Number must contain numbers only🥺!")
            continue
        
        if any(s["roll"] == roll for s in students):
            print("Roll number already exists🤦‍♀️!")
            continue
        break
    while True:
        name = input("Enter Student Name: ").strip()
        if not name:
            print("Name cannot be empty!")
            continue

        if not all(char.isalpha() or char.isspace() for char in name):
            print("Error: Name must contain letters only!")
            continue
        break
    while True:
        try:
            marks = float(input("Enter Marks (0-100): "))

            if not 0 <= marks <= 100:
                break
            print("Marks must be between 0 and 100!")

        except ValueError:
            print("🥺Please enter valid marks!")
        return

    student = {
        "roll": roll,
        "name": name,
        "marks": marks,
        "grade": calculate_grade(marks)
    }

    students.append(student)
    print("Student added successfully😊!")


def view_students(students):
    if not students:
        print("No student records found🤷‍♀️!")
        return

    print("\n--- STUDENT RECORDS ---")

    for s in students:
        print(
            f"Roll: {s['roll']} | "
            f"Name: {s['name']} | "
            f"Marks: {s['marks']} | "
            f"Grade: {s['grade']}"
        )


def search_student(students):
    roll = input("Enter Roll Number to search: ").strip()

    for s in students:
        if s["roll"] == roll:
            print("Student Found:", s)
            return

    print("Student not found!")


def update_student(students):
    roll = input("Enter Roll Number to update: ").strip()

    for s in students:
        if s["roll"] == roll:
            name = input("Enter new name: ").strip()

            if name:
                s["name"] = name

            try:
                marks = float(input("Enter new marks: "))

                if not 0 <= marks <= 100:
                    print("Marks must be between 0 and 100!")
                    return

                s["marks"] = marks
                s["grade"] = calculate_grade(marks)

                print("Student updated successfully!")
                return

            except ValueError:
                print("Invalid marks!")
                return

    print("Student not found!")


def delete_student(students):
    roll = input("Enter Roll Number to delete: ").strip()

    for s in students:
        if s["roll"] == roll:
            students.remove(s)
            print("Student deleted successfully!")
            return

    print("Student not found!")
