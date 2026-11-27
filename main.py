
from storage import load_students, save_students

from student import (
    add_student,
    view_students,
    search_student,
    update_student,
    delete_student
)


def main():

    students = load_students()

    while True:

        print("\n================================")
        print("    STUDENT MANAGEMENT SYSTEM ")
        print("================================")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student(students)
            save_students(students)

        elif choice == "2":
            view_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            update_student(students)
            save_students(students)

        elif choice == "5":
            delete_student(students)
            save_students(students)

        elif choice == "6":
            save_students(students)
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
