
from storage import load_students, save_students
from storage import load_attendance, save_attendance


# Add a new student
def add_student(student_id, name, roll_number, course, semester):

    student_id = str(student_id).strip()
    name = str(name).strip()
    roll_number = str(roll_number).strip()
    course = str(course).strip()
    semester = str(semester).strip()

    # Validate empty fields
    if not all([student_id, name, roll_number, course, semester]):
        return "Error: All fields are required."

    # Validate semester
    if not semester.isdigit() or int(semester) < 1:
        return "Error: Semester must be a positive number."

    students = load_students()

    # Check duplicate student ID
    for student in students:
        if student["student_id"] == student_id:
            return "Error: Student ID already exists."

    # Check duplicate roll number
    for student in students:
        if student["roll_number"].lower() == roll_number.lower():
            return "Error: Roll number already exists."

    # Create student dictionary
    new_student = {
        "student_id": student_id,
        "name": name,
        "roll_number": roll_number,
        "course": course,
        "semester": semester
    }

    students.append(new_student)

    if save_students(students):
        return "Student added successfully!"

    return "Error: Could not save student."


# Display all students
def display_students():

    students = load_students()

    if not students:
        print("\nNo student records found.")
        return

    print("\n" + "=" * 75)
    print("STUDENT RECORDS")
    print("=" * 75)

    print(
        f"{'ID':<12}"
        f"{'Name':<20}"
        f"{'Roll No.':<15}"
        f"{'Course':<15}"
        f"{'Semester':<10}"
    )

    print("-" * 75)

    for student in students:
        print(
            f"{student['student_id']:<12}"
            f"{student['name']:<20}"
            f"{student['roll_number']:<15}"
            f"{student['course']:<15}"
            f"{student['semester']:<10}"
        )

    print("=" * 75)


# Search for a student
def search_student(keyword):

    keyword = str(keyword).strip().lower()

    if not keyword:
        return []

    students = load_students()

    results = []

    for student in students:
        if (
            keyword in student["student_id"].lower()
            or keyword in student["name"].lower()
            or keyword in student["roll_number"].lower()
        ):
            results.append(student)

    return results


# Delete a student
def delete_student(student_id):

    student_id = str(student_id).strip()

    students = load_students()

    updated_students = [
        student for student in students
        if student["student_id"] != student_id
    ]

    if len(students) == len(updated_students):
        return "Error: Student not found."

    # Remove attendance records belonging to this student
    attendance = load_attendance()

    updated_attendance = [
        record for record in attendance
        if record["student_id"] != student_id
    ]

    if not save_students(updated_students):
        return "Error: Could not update student records."

    if not save_attendance(updated_attendance):
        return "Warning: Student deleted, but attendance records may need cleanup."

    return "Student and associated attendance records deleted successfully."
