from pathlib import Path

DATA_FILE = Path(__file__).with_name("student_grades.txt")


def calculate_average(test1, test2, test3):
    """Return the average of three test scores rounded to two decimals."""
    return round((test1 + test2 + test3) / 3, 2)


def calculate_grade(average):
    """Return the letter grade based on the average score."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def format_score(value):
    """Return a score formatted to two decimal places."""
    return f"{value:.2f}"


def load_students():
    """Load student records from the data file if it exists."""
    students = []

    if not DATA_FILE.exists():
        print("No saved records found. Starting with an empty list.")
        return students

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()
                if not line:
                    continue

                parts = line.split("|")
                if len(parts) != 7:
                    print(f"Skipping invalid record at line {line_number}.")
                    continue

                name, student_id, test1, test2, test3, average, grade = [
                    part.strip() for part in parts
                ]

                try:
                    student = {
                        "name": name,
                        "id": student_id,
                        "test1": float(test1),
                        "test2": float(test2),
                        "test3": float(test3),
                        "average": float(average),
                        "grade": grade,
                    }
                    students.append(student)
                except ValueError:
                    print(f"Skipping invalid numeric values at line {line_number}.")
    except OSError as error:
        print(f"Error reading {DATA_FILE.name}: {error}")

    return students


def save_students(students):
    """Save all student records to the data file."""
    try:
        with DATA_FILE.open("w", encoding="utf-8") as file:
            for student in students:
                file.write(
                    f"{student['name']}|{student['id']}|{student['test1']:.2f}|"
                    f"{student['test2']:.2f}|{student['test3']:.2f}|"
                    f"{student['average']:.2f}|{student['grade']}\n"
                )
        print(f"Student records saved to {DATA_FILE.name}.")
    except OSError as error:
        print(f"Error saving to {DATA_FILE.name}: {error}")


def add_student(students):
    """Prompt the user for a student record and add it to the list."""
    print("\nAdd a New Student")

    name = input("Enter student name (or type 'esc' to cancel): ").strip()
    if name.lower() == "esc":
        return False
    if not name:
        print("Student name cannot be empty.")
        return False

    student_id = input("Enter student ID (or type 'esc' to cancel): ").strip()
    if student_id.lower() == "esc":
        return False
    if not student_id:
        print("Student ID cannot be empty.")
        return False

    test_scores = []
    for index in range(1, 4):
        while True:
            score_input = input(f"Enter Test {index} score (0-100): ").strip()
            if score_input.lower() == "esc":
                return False
            try:
                score = float(score_input)
            except ValueError:
                print("Please enter a valid numeric score.")
                continue

            if 0 <= score <= 100:
                test_scores.append(score)
                break
            print("Score must be between 0 and 100.")

    average = calculate_average(*test_scores)
    grade = calculate_grade(average)

    student = {
        "name": name,
        "id": student_id,
        "test1": test_scores[0],
        "test2": test_scores[1],
        "test3": test_scores[2],
        "average": average,
        "grade": grade,
    }
    students.append(student)
    print("Student record added successfully.")
    return True


def display_students(students):
    """Display all student records in a formatted table."""
    if not students:
        print("No student records to display.")
        return

    headers = ["Name", "ID", "Test 1", "Test 2", "Test 3", "Average", "Grade"]
    rows = []
    for student in students:
        rows.append(
            [
                student["name"],
                student["id"],
                format_score(student["test1"]),
                format_score(student["test2"]),
                format_score(student["test3"]),
                format_score(student["average"]),
                student["grade"],
            ]
        )

    widths = []
    for index, header in enumerate(headers):
        values = [row[index] for row in rows]
        widths.append(max(len(header), *(len(value) for value in values)))

    print("\nStudent Records")
    print("-" * 100)
    print("  ".join(header.ljust(widths[index]) for index, header in enumerate(headers)))
    print("-" * 100)
    for row in rows:
        print("  ".join(value.ljust(widths[index]) for index, value in enumerate(row)))


def display_statistics(students):
    """Display class-level statistics for the current students."""
    if not students:
        print("No student records available for statistics.")
        return

    averages = [student["average"] for student in students]
    highest_student = max(students, key=lambda student: student["average"])
    lowest_student = min(students, key=lambda student: student["average"])
    class_average = round(sum(averages) / len(averages), 2)

    print("\nClass Statistics")
    print("-" * 50)
    print(f"Highest average: {highest_student['average']:.2f} ({highest_student['name']})")
    print(f"Lowest average:  {lowest_student['average']:.2f} ({lowest_student['name']})")
    print(f"Class average:   {class_average:.2f}")


def search_student(students):
    """Search for students by name in a case-insensitive way."""
    if not students:
        print("No student records available to search.")
        return

    query = input("Enter a name to search: ").strip()
    if not query:
        print("Search term cannot be empty.")
        return

    matches = [
        student for student in students if query.lower() in student["name"].lower()
    ]

    if not matches:
        print("No matching students found.")
        return

    print("\nMatching Students")
    for student in matches:
        print(
            f"{student['name']} | ID: {student['id']} | Average: {student['average']:.2f} | "
            f"Grade: {student['grade']}"
        )


def show_menu():
    """Display the main menu options."""
    print("\nStudent Grade Calculator")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Show Class Statistics")
    print("5. Save Records")
    print("ESC. Exit")


def main():
    """Run the student grade calculator application."""
    print("Using a list of dictionaries to store student records.")
    students = load_students()

    if students:
        print(f"Loaded {len(students)} student record(s) from {DATA_FILE.name}.")

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice.lower() in {"esc", "escape", "e"}:
            print("Saving records before exiting...")
            save_students(students)
            print("Goodbye!")
            break

        if choice == "1":
            add_student(students)
            save_students(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            display_statistics(students)
        elif choice == "5":
            save_students(students)
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()

