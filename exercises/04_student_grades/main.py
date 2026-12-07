
def calculate_gpa(grades):
    total_points = 0
    total_units = 0

    for grade, units in grades:
        total_points += grade * units
        total_units += units

    if total_units == 0:
        return 0

    return total_points / total_units


def add_student():
    first_name = input("Enter first name: ")
    last_name = input("Enter last name: ")

    grades = []

    number_of_courses = int(input("Number of courses: "))

    for i in range(number_of_courses):
        print(f"\nCourse {i + 1}")

        grade = float(input("Grade: "))
        units = int(input("Units: "))

        grades.append((grade, units))

    student = {
        "first_name": first_name,
        "last_name": last_name,
        "grades": grades
    }

    student["gpa"] = calculate_gpa(grades)

    return student


def display_students(students):
    if not students:
        print("No students registered.")
        return

    for student in students:
        full_name = student["first_name"] + " " + student["last_name"]

        print(f"{full_name}: {student['gpa']:.2f}")


def sort_students_by_gpa(students):
    sorted_students = sorted(
        students,
        key=lambda student: (
            -student["gpa"],
            student["last_name"].casefold()
        )
    )

    display_students(sorted_students)


def show_highest_and_lowest_gpa(students):
    if not students:
        print("No students registered.")
        return

    highest = max(students, key=lambda student: student["gpa"])
    lowest = min(students, key=lambda student: student["gpa"])

    print("\nHighest GPA:")
    display_students([highest])

    print("\nLowest GPA:")
    display_students([lowest])


def show_probation_students(students):
    probation_students = [
        student for student in students
        if student["gpa"] < 12
    ]

    print("\nProbation students:")
    display_students(probation_students)


def main():
    students = []

    while True:
        print("\n--- Student Grade Management ---")
        print("1. Add student")
        print("2. Show all students and GPA")
        print("3. Sort students by GPA")
        print("4. Show highest and lowest GPA")
        print("5. Show probation students")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            student = add_student()
            students.append(student)
            print("Student added successfully.")

        elif choice == "2":
            display_students(students)

        elif choice == "3":
            sort_students_by_gpa(students)

        elif choice == "4":
            show_highest_and_lowest_gpa(students)

        elif choice == "5":
            show_probation_students(students)

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()
