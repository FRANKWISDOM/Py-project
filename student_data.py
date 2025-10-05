# student_data.py
# Student Management System

students = []

def add_student():
    """
    Collects student info from user and adds to students list.
    Grades are input as comma-separated numbers (e.g., '85,90,78').
    """
    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    grades_input = input("Enter grades (comma-separated, e.g., 85,90,78): ").strip()
    if not grades_input:
        print("Grades cannot be empty.")
        return

    try:
        grades = [int(g.strip()) for g in grades_input.split(',')]
        if any(g < 0 or g > 100 for g in grades):
            print("Grades must be between 0 and 100.")
            return
    except ValueError:
        print("Invalid grades. Use numbers only.")
        return

    student = {
        "name": name,
        "grades": grades
    }
    students.append(student)
    print(f"Student '{name}' added successfully with {len(grades)} grades.")

def view_students():
    """
    Displays all students' names and grades.
    """
    if not students:
        print("No students in the system yet.")
        return

    print("\n--- All Students ---")
    for i, student in enumerate(students, 1):
        print(f"{i}. Name: {student['name']}")
        print(f"   Grades: {', '.join(map(str, student['grades']))}")
        avg = sum(student['grades']) / len(student['grades']) if student['grades'] else 0
        print(f"   Average: {avg:.2f}")
    print("--- End of List ---\n")

def get_average_grade():
    """
    Returns the overall average grade across all students.
    """
    if not students:
        return 0.0

    all_grades = []
    for student in students:
        all_grades.extend(student['grades'])

    if not all_grades:
        return 0.0

    return sum(all_grades) / len(all_grades)

# Example usage (for testing - comment out if not needed)
if __name__ == "__main__":
    # Test add_student
    add_student()  # Run interactively: Enter name/grades

    # Test view_students
    view_students()

    # Test get_average_grade
    print(f"Overall average grade: {get_average_grade():.2f}")