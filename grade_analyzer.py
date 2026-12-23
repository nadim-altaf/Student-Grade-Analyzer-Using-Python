"""Student Grade Analyzer: record marks and report academic performance."""

import csv
import json

DATA_FILE = "students.json"
CSV_FILE = "report.csv"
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
    save_students(students)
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
    print("Subject averages:")
    for subject in SUBJECTS:
        average = sum(s["marks"][subject] for s in results) / len(results)
        print(f"  {subject:<20}{average:>6.2f}")


def load_students():
    """Read saved marks and recalculate the results."""
    try:
        with open(DATA_FILE, encoding="utf-8") as file:
            saved = json.load(file)
    except FileNotFoundError:
        return {}
    return {roll: analyze_student(s["name"], roll, s["marks"])
            for roll, s in saved.items()}


def save_students(students):
    data = {roll: {"name": s["name"], "marks": s["marks"]}
            for roll, s in students.items()}
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)


def update_student(students):
    roll_no = get_text("Roll number to update: ")
    if roll_no not in students:
        print("Student not found.")
        return
    name = students[roll_no]["name"]
    print(f"Enter new marks for {name}.")
    marks = {subject: get_mark(subject) for subject in SUBJECTS}
    students[roll_no] = analyze_student(name, roll_no, marks)
    save_students(students)
    print("Marks updated.")


def delete_student(students):
    roll_no = get_text("Roll number to delete: ")
    if roll_no not in students:
        print("Student not found.")
        return
    if input(f"Delete {students[roll_no]['name']}? (y/n): ").strip().lower() == "y":
        del students[roll_no]
        save_students(students)
        print("Deleted.")


def ranked(students):
    return sorted(students.values(), key=lambda s: s["total"], reverse=True)


def show_rankings(students):
    """Rank by total marks. Equal totals share a rank."""
    if not students:
        print("No students added yet.")
        return
    print(f"\n{'Rank':<6}{'Name':<20}{'Total':>7}{'Grade':>7}")
    rank, previous = 0, None
    for position, s in enumerate(ranked(students), start=1):
        if s["total"] != previous:
            rank, previous = position, s["total"]
        print(f"{rank:<6}{s['name']:<20}{s['total']:>7g}{s['grade']:>7}")


def export_csv(students):
    if not students:
        print("No students added yet.")
        return
    try:
        with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Roll No", "Name", *SUBJECTS,
                             "Total", "Average", "Grade", "Result"])
            for s in ranked(students):
                writer.writerow([s["roll_no"], s["name"],
                                 *(s["marks"][subject] for subject in SUBJECTS),
                                 s["total"], round(s["average"], 2),
                                 s["grade"], s["status"]])
    except PermissionError:
        print(f"Close {CSV_FILE} and try again.")
        return
    print(f"Report saved to {CSV_FILE}.")


def main():
    students = load_students()  # roll number -> result dictionary
    menu = (
        ("Add student", add_student),
        ("Search student", search_student),
        ("Update marks", update_student),
        ("Delete student", delete_student),
        ("Show all reports", show_all_reports),
        ("Class summary", show_class_summary),
        ("Rankings", show_rankings),
        ("Export to CSV", export_csv),
    )
    actions = {str(number): action for number, (_, action) in enumerate(menu, 1)}
    while True:
        print("\n===== Student Grade Analyzer =====")
        for number, (label, _) in enumerate(menu, 1):
            print(f"{number}. {label}")
        print("0. Exit")
        choice = input("Choose: ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        if choice in actions:
            actions[choice](students)
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
