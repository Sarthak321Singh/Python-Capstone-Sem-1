
import re
from datetime import datetime


# Validate required text
def validate_required(value, field_name):
    value = str(value).strip()

    if not value:
        raise ValueError(f"{field_name} cannot be empty.")

    return value


# Validate student ID
def validate_student_id(student_id):
    student_id = validate_required(student_id, "Student ID")

    if not re.fullmatch(r"[A-Za-z0-9_-]+", student_id):
        raise ValueError("Student ID must contain only letters, numbers, _ or -.")

    return student_id


# Validate student name
def validate_name(name):
    name = validate_required(name, "Name")

    if not re.fullmatch(r"[A-Za-z][A-Za-z .'-]*", name):
        raise ValueError("Name must contain valid alphabetic characters.")

    return name


# Validate roll number
def validate_roll_number(roll_number):
    roll_number = validate_required(roll_number, "Roll number")

    if not re.fullmatch(r"[A-Za-z0-9/-]+", roll_number):
        raise ValueError("Invalid roll number.")

    return roll_number


# Validate course
def validate_course(course):
    return validate_required(course, "Course")


# Validate semester
def validate_semester(semester):
    semester = validate_required(semester, "Semester")

    if not semester.isdigit() or int(semester) < 1:
        raise ValueError("Semester must be a positive integer.")

    return str(int(semester))


# Validate date
def validate_date(date):
    date = validate_required(date, "Date")

    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
        raise ValueError("Date must follow YYYY-MM-DD format.")

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Invalid calendar date.")

    return date


# Validate attendance status
def validate_status(status):
    status = validate_required(status, "Attendance status").capitalize()

    if status not in ["Present", "Absent"]:
        raise ValueError("Status must be Present or Absent.")

    return status
