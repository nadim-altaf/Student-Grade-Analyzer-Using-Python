"""Student Grade Analyzer: record marks and report academic performance."""

PASS_MARK = 40   # minimum marks needed in every subject
MAX_MARK = 100
SUBJECTS = ("English", "Mathematics", "Science", "Social Studies", "Computer Science")
GRADE_BOUNDARIES = ((90, "A+"), (80, "A"), (70, "B"), (60, "C"), (50, "D"), (40, "E"))


def calculate_grade(average, passed):
    """Return the letter grade. A failed student always gets F."""
    if not passed:
        return "F"
    for minimum, grade in GRADE_BOUNDARIES:
        if average >= minimum:
            return grade
    return "F"


def analyze_student(name, roll_no, marks):
    """Build a result dictionary from a {subject: mark} dictionary."""
    total = sum(marks.values())
    average = total / len(marks)
    failed = [subject for subject, mark in marks.items() if mark < PASS_MARK]
    passed = not failed
    return {
        "name": name,
        "roll_no": roll_no,
        "marks": marks,
        "total": total,
        "average": average,
        "grade": calculate_grade(average, passed),
        "status": "PASS" if passed else "FAIL",
        "failed_subjects": failed,
    }


def get_text(prompt):
    """Ask until a non-empty value is entered."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def get_mark(subject):
    """Ask until a number between 0 and MAX_MARK is entered."""
    while True:
        try:
            mark = float(input(f"  {subject} (0-{MAX_MARK}): "))
        except ValueError:
            print("  Please enter a number.")
            continue
        if 0 <= mark <= MAX_MARK:
            return mark
        print(f"  Marks must be between 0 and {MAX_MARK}.")


def add_student(students):
    roll_no = get_text("Roll number: ")
    if roll_no in students:
        print("That roll number already exists.")
        return
    name = get_text("Student name: ")
    marks = {subject: get_mark(subject) for subject in SUBJECTS}
    students[roll_no] = analyze_student(name, roll_no, marks)
    print(f"Saved {name}.")


def show_report(student):
    print("\n" + "=" * 40)
    print(f"Name: {student['name']}    Roll No: {student['roll_no']}")
    print("-" * 40)
    for subject, mark in student["marks"].items():
        print(f"{subject:<25}{mark:>8g}")
    print("-" * 40)
    maximum = MAX_MARK * len(student["marks"])
    print(f"Total   : {student['total']:g} / {maximum}")
    print(f"Average : {student['average']:.2f}")
    print(f"Grade   : {student['grade']}")
    print(f"Result  : {student['status']}")
    if student["failed_subjects"]:
        print("Failed in: " + ", ".join(student["failed_subjects"]))
    print("=" * 40)


def search_student(students):
    student = students.get(get_text("Roll number to search: "))
    if student:
        show_report(student)
    else:
        print("Student not found.")


def show_all_reports(students):
    if not students:
        print("No students added yet.")
        return
    for student in students.values():
        show_report(student)


def show_class_summary(students):
    if not students:
        print("No students added yet.")
        return
    results = list(students.values())
    passed = sum(1 for s in results if s["status"] == "PASS")
    class_average = sum(s["average"] for s in results) / len(results)
    highest = max(s["total"] for s in results)
    toppers = [s["name"] for s in results if s["total"] == highest]

    print("\n--- Class Summary ---")
    print(f"Students      : {len(results)}")
    print(f"Passed        : {passed}")
    print(f"Failed        : {len(results) - passed}")
    print(f"Class average : {class_average:.2f}")
    print(f"Highest total : {highest:g} ({', '.join(toppers)})")


def main():
    students = {}  # roll number -> result dictionary
    actions = {
        "1": add_student,
        "2": search_student,
        "3": show_all_reports,
        "4": show_class_summary,
    }
    while True:
        print("\n===== Student Grade Analyzer =====")
        print("1. Add student\n2. Search student\n3. Show all reports")
        print("4. Class summary\n5. Exit")
        choice = input("Choose (1-5): ").strip()
        if choice == "5":
            print("Goodbye!")
            break
        if choice in actions:
            actions[choice](students)
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
